# ROBOT-GEN1

Independent robotics software research project targeting the publicly documented Green research platform from Sber Robotics Center.

The current v0.1.4 release is a local, simulation-only prototype for role documentation review and startup checklist validation. Its development objective is to prepare a civilian research demonstration for potential evaluation using the published Green research materials.

ROBOT-GEN1 is independently developed. It is not commissioned, affiliated with, or endorsed by Sber; compatibility with the physical Green robot has not been established.

## Requirements

Python 3.11 or later. No third-party packages are required.

## Run the startup checklist

```bash
python -m gen1.startup --role lab_assistant --case complete
python -m gen1.startup --role lab_assistant --case missing
python -m gen1.startup --role inventory_assistant --case complete
```

Exit codes: 0 = virtual inventory complete; 2 = missing entries; 1 = invalid profile.

## Run the role lab

```bash
python -m gen1.server
```

Open http://127.0.0.1:8765/dashboard for the demonstration workspace. The original Role Lab remains available at /.

The fire safety assistant profile is a fictional documentation checklist, not a firefighting controller.

## Tests

```bash
python -m unittest discover -s tests -v
```

For an isolated Python QA run, see [local software QA container](docs/CONTAINER_QA.md).
Docker execution has not yet been verified.

## Source layout

- `gen1/document_library.py` — read-only bundled documentation catalog.
- `web/dashboard.html` — demonstration workspace navigation.
- `web/documentation.html` — read-only Markdown source viewer.
- `gen1/fire_lab_regression.py` — software regression report for the fixed fictional fixture matrix.
- `web/fire-docs-qa.html` — local regression result viewer and JSON export.
- `gen1/fire_documentation_lab.py` — execution of eight fixed fictional paperwork cases.
- `web/fire-docs.html` — local fictional documentation test screen.
- `gen1/sample_validation.py` — validation of fixed fictional laboratory records.
- `gen1/diagnostics.py` — current virtual check diagnostics and event reports.
- `gen1/startup.py` — local, read-only virtual inventory checks.
- `profiles/` — versioned training role documents.
- `gen1/rolelab.py` — fixed synthetic data operations and role validation.
- `gen1/server.py` — loopback-only demonstration HTTP server.
- `web/history.html` — local fictional test summary history.
- `web/training-history.js` — bounded browser-only summary storage.
- `web/report-export.js` — local JSON downloads of displayed training reports.
- `web/samples.html` — local fictional sample viewer.
- `web/startup.html` — view and evaluate fixed training profiles.
- `web/index.html` — role editor, test controls and session log.
- `tests/` — automated checks.
- `docs/` — architecture and startup documentation.

## Scope

All inputs and results refer to fixed synthetic training items. Role text is documentation,
not executable instructions. The project does not connect to physical equipment, external
services, or AI models. The review checkbox is a local demonstration, not authentication.
The web server is not intended for public deployment. The Role Lab session log resets on refresh; the separate training summary history is stored locally in the browser.
GreenVLA and GreenSim have not been integrated.

## Green research reference

See [docs/GREEN_RESEARCH.md](docs/GREEN_RESEARCH.md) for public source references and [GreenVLA compatibility](docs/GREENVLA_COMPATIBILITY.md) for the documented public README/LICENSE review. See also the [Green research materials register](docs/UPSTREAM_MATERIALS.md) for the public collection and GreenSim code license. No upstream runtime or equipment integration has been added.

## Licensing status

See [NOTICE.md](NOTICE.md). A commercial licensing model is under consideration; no general license is granted by this notice.

## Training diagnostics

The startup page displays the status and UTC event sequence of the current virtual checklist review. See [docs/DIAGNOSTICS.md](docs/DIAGNOSTICS.md).

## Virtual sample diagnostics

Open http://127.0.0.1:8765/samples for the fictional record viewer. See [docs/SAMPLE_VALIDATION.md](docs/SAMPLE_VALIDATION.md).


## Local report exports

After a successful startup or sample review, select **Download JSON report** to save
a versioned snapshot of the displayed fictional results. Incomplete and review-required
results can also be exported. The browser manages the file location; no server-side report storage is created. See [docs/REPORT_EXPORT.md](docs/REPORT_EXPORT.md).


## Training history

Open http://127.0.0.1:8765/history to view and filter the last 100 explicitly requested
virtual checks completed in this browser. See [docs/TRAINING_HISTORY.md](docs/TRAINING_HISTORY.md).

## Fire safety documentation project

The independent [draft training documentation package](docs/fire-safety/README.md)
contains a document register, manual paperwork review procedure, forms and change
control. It is not executed by the application and makes no regulatory approval claim.


## Executable fire documentation lab

Run one fixed fictional paperwork case or all eight:

```bash
python -m gen1.fire_documentation_lab --case SC-001
python -m gen1.fire_documentation_lab --all
```

Open http://127.0.0.1:8765/fire-docs after starting the local server. Results are
computed automatically from the built-in examples. The draft paperwork documents
are not interpreted as instructions. See [docs/FIRE_DOCUMENTATION_LAB.md](docs/FIRE_DOCUMENTATION_LAB.md).


## Fire documentation regression tests

```bash
python -m gen1.fire_lab_regression
```

Open http://127.0.0.1:8765/fire-docs-qa after starting the local server.
Run all eight fixture checks, compare expected and actual output, and download
the current QA report. See [docs/FIRE_LAB_REGRESSION.md](docs/FIRE_LAB_REGRESSION.md).


## Demonstration release

See [docs/DEMO_RELEASE.md](docs/DEMO_RELEASE.md) for the unified workspace and
acceptance checklist. The documentation library at /documentation displays
bundled documents as read-only text. All previous local pages remain available.

## Engineering and security standard

[GRESS v1.0](docs/engineering/README.md) is the owner-approved internal engineering
and security standard for GEN1. See the [approval record](docs/engineering/APPROVAL.md)
and [QA baseline](docs/engineering/testing/QA_BASELINE_001.md) for the applicable
scope and recorded software test results. The local documentation library now
includes the complete GRESS catalog (26 engineering documents, 47 documents total),
with search and direct access from the workspace. Documentation remains read-only.

## Robot Status interface

Open /robot-status from the workspace. The interactive display uses three fixed
local examples; no device telemetry, route planning or physical commands are
connected. See [docs/ROBOT_STATUS.md](docs/ROBOT_STATUS.md).
