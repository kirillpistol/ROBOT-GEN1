# Fire documentation software regression

Application release 0.0.9. Test expectation source: FS-007, revision 0.2.

The fixed eight-case suite compares each fictional documentation result against
the independently recorded expected status. Four checks are performed for each
case: fixture identity, report schema, expected status and repeatability.
The evaluator is called twice per fixture. No user-provided records or executable
document instructions are accepted.

## Run

```bash
python -m gen1.fire_lab_regression
```

Exit code 0 indicates all eight software QA cases passed. Exit code 1 indicates
at least one failed case. The JSON report includes application and matrix versions,
UTC generation time, individual test outcomes and an aggregate summary.

In PowerShell:

```powershell
python -m gen1.fire_lab_regression | Out-File -Encoding utf8 fire-docs-qa.json
$LASTEXITCODE
```

Alternatively, start the loopback server and open /fire-docs-qa. Run the tests and
download the displayed JSON snapshot. The report is not stored on the server and
does not extend the existing startup/sample history.

A fictional paperwork result such as `paperwork_incomplete` can be a passing
software test if that is the expected result for the fixture. A passing QA run
does not establish operational readiness, regulatory compliance, or fire response
performance. Human review of the draft documentation remains separate.
