# Study room booking validator

A student requests a room for a group. The validator returns an approval or a reason for rejection. Use fictional room IDs and no student details.

## Proposed rules and examples

Use one day and integer minutes after midnight. Assume room A seats four and is booked from 10:00 to 11:00.

| Request for A | People | Expected result |
| --- | --- | --- |
| 11:00 to 12:00 | 3 | Accept, adjacent slots are allowed |
| 10:59 to 12:00 | 3 | Reject, one minute overlaps |
| 09:00 to 11:00 | 2 | Reject, includes an existing booking |
| 11:00 to 13:00 | 4 | Accept, exactly two hours at capacity |
| 11:00 to 13:01 | 4 | Reject, exceeds two hours |
| 11:00 to 12:00 | 5 | Reject, exceeds capacity |
| 11:00 to 11:00 | 1 | Reject, zero duration |
| 11:00 to 12:00 | 0 | Reject, empty group |

Also reject reversed times, out-of-day values and unknown rooms. A booking in another room should have no effect.

## Development sequence

1. Commit the supplied scaffold on main and create a feature branch for booking validation.
2. Write tests for the first two rows. Explain why the existing booking end time matters. Implement the smallest rule that satisfies both.
3. Add the remaining rules and tests. For integration, check that a saved booking prevents a second conflicting request. For regression, retain a test for a real defect found during development.
4. In Jenkins, capture a genuine unmet requirement before correcting it. Record commit IDs, build numbers, failed test, skipped packaging, fix and passing rerun. Keep the pull request and review notes.

These are proposed cases, not executed results.
