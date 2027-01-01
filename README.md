# LangChain Learning Workspace

A hands-on workspace for learning the LangChain stack (LangChain, LangGraph, LangSmith, and related tools) by building small practice programs.

## Structure

```
langchain-learning/
├── README.md        # this file
├── _docs/           # governing docs for all apps (the `docs` branch, see below)
│   └── <app-name>/  # instructions, specs, plans for that app
└── <app-name>/      # the practice program itself
```

`main` holds only the shared files. Each program lives on its own branch; see [Branches](#branches).

### The `_docs` folder

The docs for all programs live on a separate `docs` branch, checked out at `_docs/` as a git worktree. The folder stays the same whichever project branch is checked out, and project branches ignore it. After a fresh clone, create it once from the repo root:

```bash
git worktree add _docs docs
```

Commit and push doc changes from inside `_docs/`; they go to the `docs` branch.

## Branches

- **`main` is the shared base and index.** It holds `README.md`, `CLAUDE.md`, `AGENTS.md` and `.gitignore`, and no app folders.
- **`docs` holds the docs of every project.** It is independent of the other branches and is never merged into them.
- **One branch per project.** A new project branches from `main`, is named `<app-name>`, and contains only the shared files plus its own `<app-name>/`.
- **Features branch from their parent.** A feature on top of a project branches from that project's branch and is named `<app-name>-<feature>`.
- **Project branches are not merged into `main`.** That keeps every checkout focused on one piece of work.
- **The journey log is maintained on `main`.** Copies of this README on project branches may be out of date.

```
main
├── 01-hello-llm
├── 02-share-price-tool
│   └── 02-share-price-tool-weather
├── 03-structured-output
└── 04-langgraph-single-node

docs                 (independent, checked out at _docs/)
```

## Conventions

- **One folder per program.** Each practice program lives in its own top-level folder and is run on its own, independent of the others.
- **Governing docs live in `_docs/`.** For every app, create `_docs/<app-name>/` holding its instructions, specs, and plans. The docs are written first.
- **Docs first, approval before code.** The app's code is created only after its docs and plan have been reviewed and explicitly approved by the owner. No app folder or code is created before that approval.
- **Same name in both places.** `<app-name>` is identical in the app folder and its `_docs` sub folder.
- **Isolated dependencies.** Each program manages its own environment and dependencies (e.g. its own virtual environment and `requirements.txt`) so programs never interfere with each other.
- **No secrets in the repo.** API keys go in a per-app `.env` file, never committed.

## Adding a new program

1. Create the branch: `git switch -c <app-name> main` (for a feature: `git switch -c <app-name>-<feature> <app-name>`).
2. Create `_docs/<app-name>/` and write the instructions / spec / plan. Commit them from inside `_docs/`.
3. **Stop and wait for review.** The owner reviews the docs and plan and gives explicit approval (or requests changes).
4. Only after approval, create `<app-name>/` with the code and its own README on how to run it.
5. Run it standalone from inside its folder.
6. Add or update its row in the journey log on `main`.

## Journey log

| # | Branch | Based on | Topic | Status |
|---|--------|----------|-------|--------|
| 1 | `01-hello-llm` | `main` | LangChain + OpenAI: single hardcoded prompt | Written, not yet run |
| 2 | `02-share-price-tool` | `main` | Tool calling: LLM calls a fake `get_share_price` tool | Written, not yet run |
| 2a | `02-share-price-tool-weather` | `02-share-price-tool` | Tool selection: adds a fake `get_weather` tool and menu input (ECP-001) | Written, not yet run |
| 3 | `03-structured-output` | `main` | Structured output: Pydantic `Company` via `with_structured_output` | Run OK |
| 4 | `04-langgraph-single-node` | `main` | LangGraph basics: one node, state, START/END edges (no LLM) | Run OK |
