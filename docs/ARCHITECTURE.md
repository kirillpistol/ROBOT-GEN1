# Role Lab architecture

Role editor -> schema validation -> permission check -> review requirement ->
read-only synthetic operation -> session log.

A role defines a name and a subset of fixed operations. It cannot execute code
or introduce operations. The supported operations count, inspect and classify
synthetic records. Results are JSON data only, not hardware commands.

## Verification

1. Allow counting and confirm that the result contains three items.
2. Run an inspection without review and expect `review_required`.
3. Repeat with review and expect `completed`.
4. Disallow the operation and expect `blocked` even with review.
5. Attempt to add an unrecognized operation and confirm rejection.
6. Confirm that the original synthetic records are unchanged.

GreenVLA and GreenSim are outside this prototype. Their licenses,
compatibility and published virtual experiments require separate review.
