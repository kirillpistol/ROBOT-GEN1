# Virtual sample diagnostics

Version 0.0.5 adds an independent read-only viewer for three fixed
fictional laboratory records. The values use demonstration units.
They do not represent real sensor measurements or equipment limits.

Available cases:

- Complete: all three fictional values are available and numeric.
- Missing: one fictional record is absent.
- Invalid: one fictional record has an invalid value type.

The viewer reports record validity and displays the aggregate counts.
The output does not approve any physical action or certify equipment.
There is no physical sensor interface, live data collection, automation,
or external service.

## Recorded QA event integrity

The offline recording QA utility checks seven bundled fictional software
test-session event recordings. It checks JSON parsing, the event type and
required fields, sequence completeness, duplicate sequences, ordering,
nonnegative integer elapsed times, and the presence of the finish event.
It reports findings; it neither repairs records nor acts on them.

```bash
python -m gen1.recording_qa --case all
```

Only the complete fixture has status `complete`; all other fixtures require
review. A successful command exit means the report was generated, not that
every fixture was accepted. The utility accepts named fixtures only, does
not ingest external recordings, and has no simulator, sensor, action or
network interface. The fixtures are not recordings from GreenSim.

The existing Python suite (including the new fixture tests) can be run in
the local QA container after rebuilding. See [container QA](CONTAINER_QA.md).
