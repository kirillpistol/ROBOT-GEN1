# Startup checklist

The project is organized around four future workstreams:

1. Humanoid core (initial local validation only).
2. Roles and documentation (versioned JSON profiles).
3. Sensor data processing (not connected).
4. Online and offline operation (local prototype only).

## Workflow

Select a training role, read its bounded JSON document, validate the schema,
display its rules for review, compare synthetic inventory records, and return a report.

Role text is informational and is never executed as instructions. The inventory
check is a fixed read-only operation. No result signifies readiness of physical
equipment; every result refers exclusively to fictional training records.

## Profiles

`profiles/lab_assistant.json`, `profiles/inventory_assistant.json`, and
`profiles/fire_safety_assistant.json`. The latter reviews fictional safety paperwork.

`revision` identifies the document revision; `schema_version` identifies the
data format. The supported training catalog is fixed in the application.
Arbitrary operations and unknown catalog items are rejected.
