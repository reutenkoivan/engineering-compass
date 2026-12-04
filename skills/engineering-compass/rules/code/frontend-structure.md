# Frontend structure

## Implementation: files and framework boundaries

Classify changes to module ownership, entries, composition, and private
implementation. **Invariant:** orchestration and the controlled template retain
their roles regardless of file count. Visual nesting and JSX count do not define
modules. Consider any effects on Page, widget, or template responsibilities and
on presentation, accessibility, or interaction as separate responsibilities.

**Default:** a cohesive controlled part can stay in one file. A separate
template with its own children can form a directory module. Avoid a symmetric
controller/model/template scaffold. No global `pages/`, `widgets/`, `src/`, or
template-directory layout is imposed.

**Default:** `regions` groups simultaneous semantic areas; `views` groups mutually
exclusive principal presentations of one owner. Introduce either only when it
explains the real child relationship, recursively when useful. Responsive hiding
does not turn composition regions into alternative views. A conditional button,
badge, or small coherent fragment needs no view file. These are classification
directories with no entry or barrel API.
The UI owner composes their children. Private children do not become public
customization points by placement.

Illustration of UI module boundaries and private support:

```text
document-page/
├── index.tsx
└── template/
    ├── index.tsx
    └── regions/
        ├── document-list.tsx
        └── document-details/
            ├── index.tsx
            └── views/
                ├── empty.tsx
                └── content.tsx
```

Template and children consume prepared inputs/actions. A simpler template can be
`template.tsx`; independent child orchestration needs an explicit composition owner,
not hidden application state in a template.

Establish actual framework discovery, entry interfaces, environments, and constraints
before choosing placement. Keep fixed entries contractual and organize free
implementation by ownership. A framework entry may itself compose the Page when
that is one responsibility; otherwise it normalizes input into a separate Page.
A delegation file needs its own responsibility, and a fixed filename does not
justify another arbitrary entry beside private implementation. Multiple entries
may share one Page. Verify affected native discovery/build/routes; typecheck alone
does not prove discovery. Include affected native discovery, build selection
and routes in the classification. Account for effects on the delivered
contract when a public entry is affected.
No new router or framework abstraction is implied.
