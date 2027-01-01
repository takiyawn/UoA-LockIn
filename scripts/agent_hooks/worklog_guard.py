#!/usr/bin/env python3
"""Shared Stop hook: require a worklog content update after repository changes.

Baseline snapshots exclude pre-existing edits. Successful stops advance the baseline
so a later turn needs a fresh update. Three reminders cap accidental stop loops.
Change detection compares on-disk file content only, so an agent committing
already-logged, already-checkpointed changes does not by itself re-trigger a block
(committing does not alter file bytes, only which commit HEAD points to).
"""

import json

from hook_state import hook_input, read_state, snapshot, write_state

MAX_BLOCKS = 3
BLOCK_REASON = (
    'Repository files changed since this session\'s last checkpoint, but WORKLOG.md '
    'has no content update. Add your entry under the marker using the worklog '
    'instructions in AGENTS.md '
    '(Done/Decisions/Verified/Open). Re-read shared docs before editing to preserve '
    'other contributors\' entries. Update docs/handover/LATEST.md if work is unfinished.'
)


def main() -> None:
    """Emit native Stop JSON; report missing state without inventing a baseline."""
    root, marker, _ = hook_input()
    state = read_state(marker)
    if state is None:
        print(json.dumps({'systemMessage': 'worklog_guard: no session baseline; enforcement '
                          'is unverified. Update WORKLOG.md for any work and restart the session.'}))
        return
    current = snapshot(root)
    baseline = state['baseline']
    changed = current['files'] != baseline['files']
    logged = current['worklog'] != 'missing' and current['worklog'] != baseline['worklog']
    if not changed or logged:
        write_state(marker, {'baseline': current, 'blocks': 0})
        print('{}')
    elif state['blocks'] >= MAX_BLOCKS:
        print(json.dumps({'systemMessage': 'worklog_guard: WORKLOG.md still needs an update '
                          'after three reminders; allowing stop to avoid an endless loop.'}))
    else:
        state['blocks'] += 1
        write_state(marker, state)
        print(json.dumps({'decision': 'block', 'reason': BLOCK_REASON}))


if __name__ == '__main__':
    main()
