# BlockSignum

BlockSignum is a solo side project that documents and curates how on-chain events can be translated into human-readable sign narratives. The CLI synthesizes stubbed block headers, signature batches, and timestamped notes into short impressions so the tinkerer can revisit what they worked on.

## Why BlockSignum
- Capture why specific block signatures mattered during a testing sprint.
- Provide a consistent template for labeling what became reusable observers.
- Practice working through JSON/YAML workflow without deploying to any infrastructure.

## Work in Progress
The repo mimics a real-world notebook: every sprint updates the docs, an example data set, and the small tools that move data between formats. Most modules are stubs with deterministic data to keep the build simple.

## Directory Layout
- `README.md` and `docs/` explain project intent.
- `src/blocksignum/` holds the CLI code, collectors, and helpers.
- `data/` keeps sample signature captures for demos.
- `tests/` validates formatters and output builders.

## Getting Started
1. Install the project into a Python virtualenv.
2. Run the CLI with an alias like `bin/blocksignum --wallet 0xCafe`.
3. Inspect the generated digest and decide what to explore next.

## Workflow & Digest
- Keep a running log in `docs/workflow.md` so entries match the research narrative.
- Use `scripts/render_digest.py` to stitch together captures when preparing sprint notes.
- Save the CLI output to `docs/notes.md` when a signature story warrants deeper context.
