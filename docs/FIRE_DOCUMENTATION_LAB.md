# Executable fire documentation lab

Module 0.1, application release 0.0.8.

The Python module evaluates the eight fixed fictional cards in FS-006. It is
a repeatable paperwork QA demonstration, not an emergency response simulator.
It supports only built-in case identifiers. No free-text input, field data,
network monitoring, device interfaces or interpretation of document instructions
is supported.

## Run

```bash
python -m gen1.fire_documentation_lab --case SC-001
python -m gen1.fire_documentation_lab --all
python -m unittest discover -s tests -v
```

The command returns JSON with a case identifier, findings, fields, status and
three descriptive validation stages. Exit code 0 means the selected fixture
was evaluated; it does not mean all paperwork is complete or that equipment
is safe. An invalid command-line selection is rejected by argparse.

The local dashboard at /fire-docs can request one case or all eight. Results
are displayed for the current page; they are not added to the existing startup
and sample history. Save CLI output to a local file if a durable copy is needed:

```powershell
python -m gen1.fire_documentation_lab --all | Out-File -Encoding utf8 fire-docs-report.json
```

## Verification boundary

Unit tests check the expected outputs in FS-007 against the fixed fixtures,
including preservation of unknown fields and literal fictional statements.
They also verify rejection of unsupported selections. These checks cover
software behavior, not firefighting performance, actual regulatory compliance,
or operation of any physical robot.
