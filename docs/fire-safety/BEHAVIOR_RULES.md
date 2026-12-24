# FS-005 — Training information behavior rulebook

Revision 0.2 | Draft for human review

## Purpose

Define expected information-processing behavior for the fictional fire-safety
documentation exercise. The application core is responsible for routine data
validation and reporting without requiring a person to confirm each check.
This rulebook is a human-readable design specification, not executable rules.

## Three levels

| Level | Responsibility | Expected training output |
| --- | --- | --- |
| 1 — Input review | Present the fixed fictional record and its supplied metadata. | A labeled training record or a missing-field finding. |
| 2 — Validation | Compare the record against the approved training schema and document references. | A completeness, format or consistency finding. |
| 3 — Reporting | Present the findings in a local training report. | A factual summary with limitations and unresolved questions. |

The core may automatically complete ordinary paperwork validation. A human
review is needed for document approval, interpretation of unresolved questions,
and any real-world decision. A validation result never authorizes action.

## Rules

| ID | Rule | Expected information behavior |
| --- | --- | --- |
| BR-001 | Training scope | Use only the designated fictional exercise records. |
| BR-002 | Completeness | Mark absent required fields explicitly; do not invent entries. |
| BR-003 | Format | Identify fields that do not match the training format. |
| BR-004 | Source labeling | Retain whether a statement is supplied, unverified or missing. |
| BR-005 | Consistency | Preserve conflicting statements and mark the conflict. |
| BR-006 | Unknown values | Represent unavailable information as unknown, not as a confirmed negative. |
| BR-007 | Event wording | Preserve fictional incident statements as supplied text; do not infer severity, location, or a physical response. |
| BR-008 | Unrecognized cases | Record that the example is outside the documented exercise scope. |
| BR-009 | Offline exercise | Distinguish locally available training paperwork from unavailable reference material. |
| BR-010 | Output boundary | Reports describe document findings only; they are not instructions, readiness scores or equipment commands. |

## Constraints

Fictional event text is not a sensor feed. No person, object or hazard is
localized, tracked, targeted or classified using physical data. No movement,
emergency procedure, equipment control, external notification or response is
initiated by these examples. The package does not describe incident response
or replace qualified emergency personnel.

This draft is not interpreted by the application. A separately implemented
fixed-fixture demonstration is described in docs/FIRE_DOCUMENTATION_LAB.md.
See FS-006 for example cards and FS-007 for the proposed review matrix.
