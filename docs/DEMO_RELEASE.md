# ROBOT-GEN1 demonstration release 0.1.2

## Start the local workspace

Requires Python 3.11 or later. No third-party Python packages are needed.

```powershell
python -m unittest discover -s tests -v
python -m gen1.fire_lab_regression
python -m gen1.server
```

Open http://127.0.0.1:8765/dashboard in the browser.

## Available demonstrations

| Screen | Path | Purpose |
| --- | --- | --- |
| Dashboard | /dashboard | Single entry point to existing local screens |
| Robot Status | /robot-status | View fixed component and status samples |
| Role Lab | / | Fixed fictional role validation |
| Startup profiles | /startup | Fictional documentation and inventory review |
| Sample diagnostics | /samples | Validate fixed fictional records |
| Fire documentation lab | /fire-docs | Examine eight built-in paperwork examples |
| Regression tests | /fire-docs-qa | Verify expected outputs, download QA results |
| Training history | /history | Local browser history of startup/sample summaries |
| Documentation library | /documentation | Read bundled guides, GRESS and training drafts |

The original Role Lab path remains unchanged. The documentation viewer uses a
fixed catalog of bundled files and presents their Markdown as text. It neither
edits nor interprets documents as executable instructions. The library includes
44 bundled documents, including the 26 GRESS engineering and QA documents.
Use the title/section search or open GRESS directly from the workspace.

## Demonstration acceptance checklist

- All listed pages open on the local server.
- Startup profiles and sample checks still return fictional results.
- The eight-case regression completes with the expected software test outcomes.
- The report export includes the current application version.
- Previous browser history entries remain readable on the same origin.
- The documentation library displays the bundled text without permitting edits.

## Scope and limitations

This independent research demonstration is neither affiliated with nor endorsed
by Sber. It is not integrated with GreenVLA, GreenSim, physical robots, live sensors,
or equipment interfaces. It has no production backend, cloud synchronization,
or field deployment capability. Fire documentation remains unapproved, fictional
training paperwork. Passing software checks is not an operational safety decision.
