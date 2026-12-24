# ROBOT-GEN1

Independent robotics software research project targeting the publicly documented Green research platform from Sber Robotics Center.

The current v0.0.6 release is a local, simulation-only prototype for role documentation review and startup checklist validation. Its development objective is to prepare a civilian research demonstration for potential evaluation using the published Green research materials.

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

Open http://127.0.0.1:8765 or http://127.0.0.1:8765/startup for the training profile menu.

The fire safety assistant profile is a fictional documentation checklist, not a firefighting controller.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Source layout

- `gen1/sample_validation.py` — validation of fixed fictional laboratory records.
- `gen1/diagnostics.py` — current virtual check diagnostics and event reports.
- `gen1/startup.py` — local, read-only virtual inventory checks.
- `profiles/` — versioned training role documents.
- `gen1/rolelab.py` — fixed synthetic data operations and role validation.
- `gen1/server.py` — loopback-only demonstration HTTP server.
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
The web server is not intended for public deployment. The session log resets on refresh.
GreenVLA and GreenSim have not been integrated.

## Green research reference

See [docs/GREEN_RESEARCH.md](docs/GREEN_RESEARCH.md) for public source references and compatibility status.

## Licensing status

See [NOTICE.md](NOTICE.md). A commercial licensing model is under consideration; no general license is granted by this notice.

## Training diagnostics

The startup page displays the status and UTC event sequence of the current virtual checklist review. See [docs/DIAGNOSTICS.md](docs/DIAGNOSTICS.md).

## Virtual sample diagnostics

Open http://127.0.0.1:8765/samples for the fictional record viewer. See [docs/SAMPLE_VALIDATION.md](docs/SAMPLE_VALIDATION.md).


## Local report exports

After a successful startup or sample review, select **Download JSON report** to save
a versioned snapshot of the displayed fictional results. Incomplete and review-required
results can also be exported. The browser manages the file location; no automatic
history or server-side report storage is created. See [docs/REPORT_EXPORT.md](docs/REPORT_EXPORT.md).
