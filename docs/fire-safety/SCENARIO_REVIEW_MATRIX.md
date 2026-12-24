# FS-007 — Situation review matrix

Revision 0.2 | Draft for human review

This is a document-level review matrix. The fixed fictional case outputs are
now covered by automated software tests in gen1.fire_documentation_lab. The
planned status refers to human document review only; no physical robot or fire
response simulation has been tested. The labels describe paperwork findings.

| Test ID | Card | Check | Expected information result | Status |
| --- | --- | --- | --- | --- |
| ST-001 | SC-001 | Complete fictional form set | paperwork_complete | Planned |
| ST-002 | SC-002 | Expected training form absent | paperwork_incomplete | Planned |
| ST-003 | SC-003 | Field type mismatches schema | format_invalid | Planned |
| ST-004 | SC-004 | Two conflicting form revisions | conflict_recorded | Planned |
| ST-005 | SC-005 | Supplied fictional smoke text | unverified_statement | Planned |
| ST-006 | SC-006 | Supplied fictional assistance text | unverified_statement | Planned |
| ST-007 | SC-007 | Reference marked unavailable | reference_unavailable | Planned |
| ST-008 | SC-008 | No documented training card | outside_training_scope | Planned |

## Review criteria

- The expected output is descriptive, not an instruction.
- All statements retain their fictional and verification labels.
- Missing values are not silently replaced.
- Ordinary documentation validation requires no repeated manual confirmation.
- No review outcome implies approval for physical action.
- A reviewer records human document review separately; planned reviews are not claimed as passed.

## Result form

| Field | Entry |
| --- | --- |
| Test ID | |
| Document revision | |
| Observed information result | |
| Matches expected result? | |
| Reviewer comments | |
| Review date | |
| Disposition | |
