import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github/scripts"))
import release


class ReleaseAutomationTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="compass-release-test-")
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.checkout = self.root / "publisher"
        self.checkout.mkdir()
        self.remote = self.root / "origin.git"
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.checkout)
        self.git("init", "-qb", "main")
        self.git("init", "--bare", "-q", str(self.remote))
        self.git("remote", "add", "origin", str(self.remote))
        self.git("config", "user.name", "Release Test")
        self.git("config", "user.email", "test@example.invalid")
        config = patch.object(release, "REPOSITORY", "example/engineering-compass")
        config.start()
        self.addCleanup(config.stop)
        self.write(release.CATALOG, (ROOT / release.CATALOG).read_text())
        self.write("README.md", "A source repository.\n")
        for name in ("engineering-compass", "engineering-compass-setup", "engineering-compass-update"):
            self.write(f"skills/{name}/SKILL.md", f"# {name}\n")
        self.write(f"{release.UPDATE}/migrations/initial.md", "Original published migration.\n")
        self.write(release.RELEASE_MAP, "| `0.1.0` | — | [initial.md](migrations/initial.md) |\n")
        self.manifest("0.1.0")
        self.base = self.commit("Initial release")
        self.git("tag", "-am", "First release", "v0.1.0")
        self.git("push", "-q", "origin", "main", "refs/tags/v0.1.0")

        self.published = {"v0.1.0"}
        self.created = []
        self.delivery_prs = {}
        self.delivery_pr_creates = 0
        self.immutable_releases = True
        self.native_run = release.run
        provider = patch.multiple(release, github_api=self.github_api, run=self.run_command)
        provider.start()
        self.addCleanup(provider.stop)

    def git(self, *args):
        return subprocess.check_output(["git", *args], text=True, stderr=subprocess.PIPE).strip()

    def write(self, path, value):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value)

    def manifest(self, version):
        self.write("plugin.json", json.dumps({"name": "engineering-compass", "version": version}))

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD")

    def next_release(self):
        self.manifest("0.2.0")
        with Path(release.RELEASE_MAP).open("a") as output:
            output.write("| `0.2.0` | `0.1.0` | — |\n")
        self.write("skills/engineering-compass/SKILL.md", "# Updated skill\n")
        return self.commit("Publish new package")

    def merge_release(self):
        self.git("switch", "-qc", "candidate")
        self.next_release()
        self.git("switch", "-q", "main")
        self.git("merge", "--no-ff", "-qm", "Merge release", "candidate")
        self.git("push", "-q", "origin", "main")
        return self.git("rev-parse", "HEAD")

    def seed_channel(self):
        tree = release.channel_tree(self.base, "v0.1.0")
        channel = self.git("commit-tree", tree, "-p", self.base, "-m", "Initial channel")
        self.git("push", "-q", "origin", f"{channel}:{release.CHANNEL}")
        return channel

    def merge_delivery_pr(self, base, head):
        self.assertEqual(release.remote_commit(release.CHANNEL), base)
        tree = self.git("rev-parse", f"{head}^{{tree}}")
        merge = self.git("commit-tree", tree, "-p", base, "-p", head, "-m", "Merge delivery PR")
        self.git("push", "-q", "origin", f"{merge}:{release.CHANNEL}")
        return merge

    def github_api(self, path, *, missing_ok=False):
        if path == "immutable-releases":
            return {"enabled": self.immutable_releases}
        tag = path.rsplit("/", 1)[-1]
        if tag not in self.published and missing_ok:
            return None
        if tag not in self.published:
            self.fail(f"Unexpected lookup {path}")
        return {"tag_name": tag, "draft": False, "prerelease": False, "immutable": True}

    def run_command(self, *args, **options):
        if args[:3] == ("gh", "release", "create"):
            self.git("ls-remote", "--exit-code", "origin", f"refs/tags/{args[3]}")
            self.created.append(args[3])
            self.published.add(args[3])
            return None
        if args[:2] == ("gh", "pr"):
            self.assertEqual(args[args.index("--repo") + 1], f"github.com/{release.REPOSITORY}")
            self.assertEqual(args[args.index("--base") + 1], "release")
            branch = args[args.index("--head") + 1]
            if args[2] == "create":
                self.assertIn("--draft", args)
                self.assertNotIn(branch, self.delivery_prs)
                head = release.remote_commit(f"refs/heads/{branch}")
                self.assertIsNotNone(head)
                self.delivery_pr_creates += 1
                self.delivery_prs[branch] = {
                    "headRefOid": head,
                    "isCrossRepository": False,
                    "url": f"https://github.com/{release.REPOSITORY}/pull/{self.delivery_pr_creates}",
                }
                return subprocess.CompletedProcess(args, 0, "", "")
            self.assertEqual(args[2], "list")
            pulls = [self.delivery_prs[branch]] if branch in self.delivery_prs else []
            return subprocess.CompletedProcess(args, 0, json.dumps(pulls), "")
        return self.native_run(*args, **options)

    def test_docs_only_does_not_produce_a_candidate(self):
        self.write("README.md", "Only the documentation changed.\n")
        self.assertIsNone(release.check_candidate(self.base, self.commit("Edit docs")))

    def test_package_change_requires_a_version_and_append_only_map(self):
        self.write("skills/engineering-compass/SKILL.md", "# Unversioned change\n")
        with self.assertRaisesRegex(ValueError, "Bump plugin.json"):
            release.check_candidate(self.base, self.commit("Unversioned change"))
        self.next_release()
        self.write(f"{release.UPDATE}/migrations/initial.md", "Rewritten history.\n")
        with self.assertRaisesRegex(ValueError, "Published migration changed"):
            release.check_candidate(self.base, self.commit("Rewrite historical migration"))

    def test_tagged_package_keeps_its_public_installation_id(self):
        self.next_release()
        catalog = json.loads(Path(release.CATALOG).read_text())
        catalog["name"] = "renamed-marketplace"
        self.write(release.CATALOG, json.dumps(catalog))
        with self.assertRaisesRegex(ValueError, "Preserve the published marketplace and plugin ID"):
            release.check_candidate(self.base, self.commit("Rename marketplace"))

    def test_tag_only_recovery_publishes_once_and_preserves_the_channel(self):
        commit = self.merge_release()
        self.git("push", "-q", "origin", f"{commit}:refs/tags/v0.2.0")
        with self.assertRaisesRegex(ValueError, "confirmed published"):
            release.prepare_delivery("v0.2.0", "missing")
        release.publish(commit)
        release.publish(commit)
        self.assertEqual(self.created, ["v0.2.0"])
        self.assertIsNone(release.remote_commit(release.CHANNEL))

    def test_existing_version_tag_cannot_be_reassigned(self):
        commit = self.merge_release()
        self.git("push", "-q", "origin", f"{self.base}:refs/tags/v0.2.0")
        with self.assertRaisesRegex(ValueError, "already identifies a different commit"):
            release.publish(commit)
        self.assertEqual(release.remote_commit("refs/tags/v0.2.0"), self.base)
        self.assertEqual(self.created, [])

    def test_publication_checks_immutability_before_creating_the_tag(self):
        commit = self.merge_release()
        self.immutable_releases = False
        with self.assertRaisesRegex(ValueError, "Enable immutable releases"):
            release.publish(commit)
        self.assertIsNone(release.remote_commit("refs/tags/v0.2.0"))
        self.assertEqual(self.created, [])

    def test_publication_requires_an_actual_main_merge(self):
        draft = self.next_release()
        with self.assertRaisesRegex(ValueError, "first-parent history"):
            release.publish(draft)
        self.git("push", "-q", "origin", "main")
        with self.assertRaisesRegex(ValueError, "native pull-request merge"):
            release.publish(draft)
        self.assertEqual(self.created, [])

    def test_delivery_and_rollback_pass_through_a_pr(self):
        commit = self.merge_release()
        release.publish(commit)
        initial_channel = self.seed_channel()
        release.prepare_delivery("v0.1.0", initial_channel)
        self.assertEqual(self.delivery_pr_creates, 0)

        release.prepare_delivery("v0.2.0", initial_channel)
        release.prepare_delivery("v0.2.0", initial_channel)
        self.assertEqual(self.delivery_pr_creates, 1)
        self.assertEqual(release.remote_commit(release.CHANNEL), initial_channel)
        with self.assertRaisesRegex(ValueError, "does not match"):
            release.verify_delivery("v0.2.0", initial_channel)
        head = self.delivery_prs[f"codex/deliver/v0.2.0-{initial_channel}"]["headRefOid"]
        self.assertEqual(self.git("rev-parse", f"{head}^"), initial_channel)
        next_channel = self.merge_delivery_pr(initial_channel, head)
        release.verify_delivery("v0.2.0", next_channel)

        with self.assertRaisesRegex(ValueError, "Expected release head"):
            release.prepare_delivery("v0.1.0", initial_channel)
        self.assertEqual(self.delivery_pr_creates, 1)
        release.prepare_delivery("v0.1.0", next_channel)
        self.assertEqual(self.delivery_pr_creates, 2)
        self.assertEqual(release.remote_commit(release.CHANNEL), next_channel)
        rollback_head = self.delivery_prs[f"codex/deliver/v0.1.0-{next_channel}"]["headRefOid"]
        self.assertEqual(self.git("rev-parse", f"{rollback_head}^"), next_channel)
        rollback = self.merge_delivery_pr(next_channel, rollback_head)
        release.verify_delivery("v0.1.0", rollback)
        self.assertEqual(self.git("rev-parse", f"{rollback}:skills"), self.git("rev-parse", f"{self.base}:skills"))
        catalog = json.loads(self.git("show", f"{rollback}:{release.CATALOG}"))
        self.assertEqual(catalog["plugins"][0]["source"], {
            "source": "url", "url": "https://github.com/example/engineering-compass.git", "ref": "v0.1.0",
        })
        self.assertEqual(release.remote_commit("refs/tags/v0.1.0"), self.base)
        self.assertEqual(release.remote_commit("refs/tags/v0.2.0"), commit)
