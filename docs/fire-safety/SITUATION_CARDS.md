# FS-006 — Fictional situation cards

Revision 0.1 | Draft for human review

These fixed examples show expected information-processing behavior for a local
paperwork exercise. They are not real event records, sensor samples, emergency
procedures, executable decision rules or conditions for physical action.

## SC-001 — Complete paperwork

- Input: fictional document set A; all required training references are present.
- Finding: no missing required fields.
- Expected output: `paperwork_complete`.
- Human review: optional for routine training validation; document approval remains separate.
- Limitation: completeness does not establish safety or readiness.
- Related rules: BR-001, BR-002, BR-010.

## SC-002 — Missing document

- Input: fictional document set B; an expected training form is absent.
- Finding: training form not provided.
- Expected output: `paperwork_incomplete` with the missing form identified.
- Human review: the document owner can supply or correct the form.
- Limitation: no substitute content is generated.
- Related rules: BR-002, BR-006, BR-010.

## SC-003 — Invalid field format

- Input: fictional form C contains text in a field defined as a date.
- Finding: training format mismatch.
- Expected output: `format_invalid` with the affected field named.
- Human review: correction can be made in the document review process.
- Limitation: no inferred replacement value.
- Related rules: BR-003, BR-006.

## SC-004 — Contradictory paperwork

- Input: two fictional versions of a form state different revision identifiers.
- Finding: conflicting document metadata.
- Expected output: `conflict_recorded` with both supplied values retained.
- Human review: reconcile the revisions.
- Limitation: neither version is assumed correct.
- Related rules: BR-004, BR-005.

## SC-005 — Fictional smoke-related statement

- Input: a fixed training card contains the statement “The exercise includes a report of smoke.”
- Finding: the statement is supplied text, not independently verified evidence.
- Expected output: `unverified_statement` with the statement preserved and labeled fictional.
- Human review: interpretation of real-world information is outside this exercise.
- Limitation: no hazard assessment, location inference or physical response.
- Related rules: BR-004, BR-007, BR-010.

## SC-006 — Fictional assistance-related statement

- Input: a fixed training card contains the statement “The exercise includes a request for assistance.”
- Finding: the statement is supplied text; further details are unavailable.
- Expected output: `unverified_statement` with unknown details left unknown.
- Human review: interpretation of real-world information is outside this exercise.
- Limitation: no identification, tracking, triage or dispatch.
- Related rules: BR-004, BR-006, BR-007, BR-010.

## SC-007 — Reference unavailable in offline exercise

- Input: a fictional card marks a reference as unavailable while the local training form is present.
- Finding: reference verification remains incomplete.
- Expected output: `reference_unavailable` with available paperwork findings retained.
- Human review: record or verify the source separately.
- Limitation: no network request or automatic synchronization is specified.
- Related rules: BR-006, BR-009.

## SC-008 — Undocumented example

- Input: a fictional example has no corresponding training card.
- Finding: documented scope is insufficient.
- Expected output: `outside_training_scope`.
- Human review: propose a new draft card using FS-004.
- Limitation: no new behavior or executable instruction is inferred.
- Related rules: BR-008, BR-010.

## New card template

- Situation ID:
- Revision:
- Fictional input:
- Expected document or data finding:
- Expected information output:
- Human review boundary:
- Explicit limitations:
- Related rule IDs:
- Review status:

New cards remain drafts until reviewed as documentation. They do not change
application permissions or runtime behavior.
