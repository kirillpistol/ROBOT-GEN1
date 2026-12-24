# ROBOT-GEN1

Local, simulation-only role validation and startup checklist prototype (v0.0.3).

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

- `gen1/startup.py` — local, read-only virtual inventory checks.
- `profiles/` — versioned training role documents.
- `gen1/rolelab.py` — fixed synthetic data operations and role validation.
- `gen1/server.py` — loopback-only demonstration HTTP server.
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
