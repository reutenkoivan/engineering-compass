"""Validate, publish, and prepare delivery of Engineering Compass releases."""

import argparse
import json
import os
import re
import subprocess
import sys
from typing import NamedTuple


CATALOG = ".agents/plugins/marketplace.json"
PLUGIN_NAME = "engineering-compass"
UPDATE = "skills/engineering-compass-update"
RELEASE_MAP = f"{UPDATE}/release-map.md"
PACKAGE = ("skills", "plugin.json", CATALOG)
CHANNEL_BRANCH = "release"
CHANNEL = f"refs/heads/{CHANNEL_BRANCH}"
MAIN = "refs/heads/main"
REPOSITORY = "reutenkoivan/engineering-compass"
REPOSITORY_ID = 1469851372
OWNER_ID = 37533785
VERSION = r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"
OBJECT_ID = r"(?:[a-f0-9]{40}|[a-f0-9]{64})"
MIGRATION = re.compile(r"\[([^\]]+)\]\((migrations/[a-z0-9-]+\.md)\)")


class ReleaseRow(NamedTuple):
    version: str
    previous: str
    migrations: str


class Candidate(NamedTuple):
    base: str
    commit: str
    version: str
    previous: str


def release_rows(contents):
    return [
        ReleaseRow(*(cell.strip().strip("`") for cell in line.split("|")[1:-1]))
        for line in contents.splitlines()
        if line.startswith("| `")
    ]


def run(*args, check=True, data=None):
    result = subprocess.run(args, input=data, text=True, capture_output=True, check=False)
    if check and result.returncode:
        raise ValueError(f"{args[0]} {args[1]} failed: {result.stderr.strip()}")
    return result


def git(*args, data=None):
    return run("git", "--no-replace-objects", *args, data=data).stdout.strip()


def read_at(commit, path):
    return git("show", f"{commit}:{path}")


def version_key(version):
    if not isinstance(version, str) or not re.fullmatch(VERSION, version):
        raise ValueError(f"Expected a release version (MAJOR.MINOR.PATCH), found {version!r}")
    return tuple(map(int, version.split(".")))


def tag_version(tag):
    if not re.fullmatch(f"v{VERSION}", tag):
        raise ValueError(f"Expected a version tag, found {tag!r}")
    return tag[1:]


def check_candidate(base, commit):
    for revision in (base, commit):
        if not re.fullmatch(OBJECT_ID, revision) or git("rev-parse", f"{revision}^{{commit}}") != revision:
            raise ValueError(f"Expected an available commit, found {revision!r}")
    git("merge-base", "--is-ancestor", base, commit)
    if not git("diff", "--name-only", base, commit, "--", *PACKAGE):
        return None

    previous = json.loads(read_at(base, "plugin.json"))["version"]
    version = json.loads(read_at(commit, "plugin.json"))["version"]
    if version_key(version) <= version_key(previous):
        raise ValueError(f"The package changed. Bump plugin.json above {previous}, found {version}.")

    old_rows = release_rows(read_at(base, RELEASE_MAP))
    rows = release_rows(read_at(commit, RELEASE_MAP))
    if not old_rows or old_rows[-1].version != previous or rows[:-1] != old_rows:
        raise ValueError("Preserve the previous release map and append exactly one row.")
    if rows[-1][:2] != (version, previous):
        raise ValueError(f"The new release map row must bind {version} to predecessor {previous}.")
    for row in old_rows:
        for _, path in MIGRATION.findall(row.migrations):
            if git("diff", "--name-only", base, commit, "--", f"{UPDATE}/{path}"):
                raise ValueError(f"Published migration changed: {path}. Append a follow-up instead.")
    tagged_catalog(commit)
    return Candidate(base, commit, version, previous)


def github_api(path, *, missing_ok=False):
    result = run("gh", "api", "--hostname", "github.com", "--include",
                 f"repos/{REPOSITORY}/{path}", check=False)
    headers, _, body = result.stdout.partition("\n\n")
    if missing_ok and headers.splitlines() and re.match(r"HTTP/\S+ 404\b", headers.splitlines()[0]):
        return None
    if result.returncode:
        raise ValueError(f"GitHub API {path} failed: {result.stderr.strip()}")
    return json.loads(body)


def require_owner():
    if os.environ.get("GITHUB_ACTIONS") == "true":
        raise ValueError("Run publication and delivery in the owner's environment.")
    if int(run("gh", "api", "--hostname", "github.com", "user", "--jq", ".id").stdout) != OWNER_ID:
        raise ValueError("Use the repository owner's GitHub session.")
    if int(run("gh", "api", "--hostname", "github.com", f"repos/{REPOSITORY}", "--jq", ".id").stdout) != REPOSITORY_ID:
        raise ValueError("The GitHub repository ID does not match the release repository.")
    origins = (f"https://github.com/{REPOSITORY}.git", f"git@github.com:{REPOSITORY}.git")
    if (git("remote", "get-url", "origin") not in origins
            or git("remote", "get-url", "--push", "--all", "origin") not in origins):
        raise ValueError("Use a maintainer checkout with the canonical origin.")


def remote_commit(ref):
    result = run("git", "ls-remote", "--exit-code", "origin", ref, check=False)
    if result.returncode == 2:
        return None
    if result.returncode:
        raise ValueError(f"Cannot read {ref}: {result.stderr.strip()}")
    git("fetch", "--no-tags", "origin", ref)
    return git("rev-parse", "FETCH_HEAD^{commit}")


def published_commit(tag):
    version = tag_version(tag)
    release = github_api(f"releases/tags/{tag}", missing_ok=True)
    if not release or release["tag_name"] != tag or release["draft"] or release["prerelease"]:
        raise ValueError(f"{tag} needs a confirmed published GitHub Release.")
    commit = remote_commit(f"refs/tags/{tag}")
    if not commit or json.loads(read_at(commit, "plugin.json"))["version"] != version:
        raise ValueError(f"Published tag {tag} does not identify its declared package version.")
    if release_rows(read_at(commit, RELEASE_MAP))[-1].version != version:
        raise ValueError(f"Published tag {tag} does not match its release map.")
    return commit


def publish(commit):
    if not isinstance(commit, str) or not re.fullmatch(OBJECT_ID, commit):
        raise ValueError("Supply the exact merged main SHA.")
    main = remote_commit(MAIN)
    if not main or commit not in git("rev-list", "--first-parent", main).splitlines():
        raise ValueError("The candidate must be in the first-parent history of main.")
    if git("diff", "--name-only", commit, main, "--", *PACKAGE):
        raise ValueError("The package on main changed after the candidate.")
    parents = git("rev-list", "-n", "1", "--parents", commit).split()
    if len(parents) != 3:
        raise ValueError("The candidate must be a native pull-request merge commit.")
    evidence = check_candidate(parents[1], commit)
    if evidence is None:
        raise ValueError("Publication requires an exact package change.")
    version, previous, commit = evidence.version, evidence.previous, evidence.commit
    tag = f"v{version}"
    prior = published_commit(f"v{previous}")
    if git("diff", "--name-only", prior, evidence.base, "--", *PACKAGE):
        raise ValueError(f"The main baseline disagrees with published predecessor v{previous}.")
    git("merge-base", "--is-ancestor", prior, evidence.base)

    ref = f"refs/tags/{tag}"
    existing = remote_commit(ref)
    if existing and existing != commit:
        raise ValueError(f"{tag} already identifies a different commit.")
    release = github_api(f"releases/tags/{tag}", missing_ok=True)
    if release is None:
        if not github_api("immutable-releases")["enabled"]:
            raise ValueError("Enable immutable releases before creating a new version Release.")
        if existing is None:
            git("push", "origin", f"{commit}:{ref}")
        row = release_rows(read_at(commit, RELEASE_MAP))[-1]
        url = repository_url()
        links = [f"- [{name}]({url}/blob/{tag}/{UPDATE}/{path})" for name, path in MIGRATION.findall(row.migrations)]
        notes = ["--notes", "Migration instructions\n\n" + "\n".join(links)] if links else []
        run("gh", "release", "create", tag, "--repo", f"github.com/{REPOSITORY}", "--verify-tag",
            "--generate-notes", "--title", tag, "--notes-start-tag", f"v{previous}", *notes)
        if not github_api(f"releases/tags/{tag}")["immutable"]:
            raise ValueError(f"{tag} was created without immutable release metadata. Inspect its state.")
    if published_commit(tag) != commit:
        raise ValueError(f"{tag} does not resolve to the verified push after publication.")
    print(f"Published {tag} from {commit}.")


def repository_url():
    return f"https://github.com/{REPOSITORY}"


def tagged_catalog(commit):
    catalog = json.loads(read_at(commit, CATALOG))
    name = json.loads(read_at(commit, "plugin.json"))["name"]
    if catalog["name"] != PLUGIN_NAME or name != PLUGIN_NAME:
        raise ValueError(f"Preserve the published marketplace and plugin ID {PLUGIN_NAME}@{PLUGIN_NAME}.")
    if (len(catalog["plugins"]) != 1 or catalog["plugins"][0]["name"] != PLUGIN_NAME
            or catalog["plugins"][0]["source"] != {"source": "local", "path": "./"}):
        raise ValueError("The tagged marketplace must expose the root package as its single plugin.")
    for name in (PLUGIN_NAME, f"{PLUGIN_NAME}-setup", f"{PLUGIN_NAME}-update"):
        path = f"skills/{name}/SKILL.md"
        entry = git("ls-tree", commit, "--", path)
        if not entry.startswith(("100644 blob ", "100755 blob ")):
            raise ValueError(f"The package needs a regular file at {path}.")
    return catalog


def channel_tree(commit, tag):
    catalog = tagged_catalog(commit)
    catalog["plugins"][0]["source"] = {"source": "url", "url": f"{repository_url()}.git", "ref": tag}
    blob = git("hash-object", "-w", "--stdin", data=json.dumps(catalog, indent=2) + "\n")
    plugins = git("mktree", data=f"100644 blob {blob}\tmarketplace.json\n")
    agents = git("mktree", data=f"040000 tree {plugins}\tplugins\n")
    package = git("ls-tree", commit, "--", "skills", "plugin.json")
    return git("mktree", data=f"040000 tree {agents}\t.agents\n{package}\n")


def delivery_base(expected):
    current = remote_commit(CHANNEL)
    if current is None or expected != current:
        raise ValueError(f"Expected release head {expected!r}; found {current or 'missing'}. Review and retry.")
    return current


def open_delivery_pr(branch, head, tag, base):
    target = ("--repo", f"github.com/{REPOSITORY}", "--base", CHANNEL_BRANCH, "--head", branch)
    listing = ("gh", "pr", "list", *target, "--state", "open",
               "--json", "headRefOid,isCrossRepository,url")
    pulls = [pr for pr in json.loads(run(*listing).stdout) if not pr["isCrossRepository"]]
    if not pulls:
        body = (f"Deliver the package built from published tag `{tag}`.\n\n"
                f"Expected release base: `{base}`\n\nDelivery head: `{head}`")
        result = run("gh", "pr", "create", *target, "--draft", "--title", f"Deliver {tag}",
                     "--body-file", "-", data=body, check=False)
        pulls = [pr for pr in json.loads(run(*listing).stdout) if not pr["isCrossRepository"]]
        if not pulls:
            raise ValueError(f"Could not confirm a delivery PR for {branch}. {result.stderr.strip()}")
    if len(pulls) != 1 or pulls[0]["headRefOid"] != head:
        raise ValueError(f"The open delivery PR does not match {head}. Inspect {branch}.")
    return pulls[0]["url"]


def prepare_delivery(tag, expected):
    commit = published_commit(tag)
    base = delivery_base(expected)
    tree = channel_tree(commit, tag)
    if git("rev-parse", f"{base}^{{tree}}") == tree:
        print(f"release already delivers {tag} at {base}.")
        return
    if json.loads(read_at(base, "plugin.json"))["version"] == tag_version(tag):
        raise ValueError(f"release already claims {tag} but its delivered contents disagree.")

    branch = f"codex/deliver/{tag}-{base}"
    ref = f"refs/heads/{branch}"
    head = remote_commit(ref)
    if head is None:
        delivery = git("commit-tree", tree, "-p", base, "-m", f"Deliver {tag}")
        result = run("git", "push", "origin", f"{delivery}:{ref}", check=False)
        head = remote_commit(ref)
        if head is None:
            raise ValueError(f"Could not confirm delivery branch {branch}. {result.stderr.strip()}")

    if git("rev-list", "-n", "1", "--parents", head).split() != [head, base] or (
            git("rev-parse", f"{head}^{{tree}}") != tree):
        raise ValueError(f"{branch} does not contain the expected delivery commit. Inspect the branch.")
    delivery_base(base)
    print(open_delivery_pr(branch, head, tag, base))


def verify_delivery(tag, expected):
    commit = published_commit(tag)
    current = delivery_base(expected)
    if git("rev-parse", f"{current}^{{tree}}") != channel_tree(commit, tag):
        raise ValueError(f"release at {current} does not match the package built from {tag}.")
    print(f"release delivers {tag} at {current}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("publish").add_argument("commit")
    for name in ("prepare-delivery", "verify-delivery"):
        delivery = commands.add_parser(name)
        delivery.add_argument("tag")
        delivery.add_argument("expected_release_sha")
    args = parser.parse_args()
    require_owner()
    if args.command == "publish":
        publish(args.commit)
    elif args.command == "prepare-delivery":
        prepare_delivery(args.tag, args.expected_release_sha)
    else:
        verify_delivery(args.tag, args.expected_release_sha)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, IndexError, TypeError) as error:
        sys.exit(str(error))
