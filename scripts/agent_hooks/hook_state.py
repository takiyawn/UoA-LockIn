"""Shared hook input and session snapshots for Codex and Claude Code.

Only Git-visible file fingerprints are persisted; file contents and transcripts
are never stored. Agent/session keys prevent clients overwriting each other's state.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def hook_input() -> tuple[Path, Path, dict]:
    """Read required client/session identity; return root, state path, and payload.

    Invalid payloads or missing Git roots raise errors rather than silently claiming
    enforcement succeeded. State filenames use a hash so arbitrary IDs stay local.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent', choices=('codex', 'claude'), required=True)
    args = parser.parse_args()
    payload = json.load(sys.stdin)
    if not isinstance(payload, dict) or not isinstance(payload.get('session_id'), str) or not payload['session_id']:
        raise ValueError('Hook input requires a non-empty string session_id')
    root = Path(__file__).resolve().parents[2]
    actual = subprocess.run(
        ['git', 'rev-parse', '--show-toplevel'], cwd=root,
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    if Path(actual).resolve() != root:
        raise ValueError('Hook scripts must live in the project Git root')
    key = hashlib.sha256(payload['session_id'].encode()).hexdigest()
    return root, root / '.agent-state' / args.agent / f'{key}.json', payload


def fingerprint(path: Path) -> str:
    """Hash a file's bytes or symlink target without following a symlink.

    Missing files return a sentinel; other I/O failures propagate to the hook host.
    """
    if path.is_symlink():
        return 'link:' + hashlib.sha256(os.fsencode(os.readlink(path))).hexdigest()
    if not path.exists():
        return 'missing'
    if path.is_dir():
        return 'directory'
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return f'{path.stat().st_mode & 0o111}:{digest.hexdigest()}'


def snapshot(root: Path) -> dict:
    """Capture tracked/unignored file content state, with worklog kept separate.

    Fingerprints read bytes on disk, so committing already-present changes (which
    leaves disk content untouched) never appears as a new change by itself; only
    actual content edits do. Null-delimited Git output preserves unusual filenames.
    Ignored runtime files and symlink contents outside the checkout are excluded.
    """
    result = subprocess.run(
        ['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
        cwd=root, check=True, capture_output=True,
    )
    paths = {os.fsdecode(name) for name in result.stdout.split(b'\0') if name}
    files = {
        name: fingerprint(root / name) for name in sorted(paths)
        if name != 'WORKLOG.md' and not name.startswith('.agent-state/')
    }
    return {'files': files, 'worklog': fingerprint(root / 'WORKLOG.md')}


def read_state(path: Path) -> dict | None:
    """Load validated session state; return None only when the marker is absent."""
    if not path.exists():
        return None
    state = json.loads(path.read_text(encoding='utf-8'))
    baseline = state.get('baseline') if isinstance(state, dict) else None
    if (not isinstance(baseline, dict) or not isinstance(baseline.get('files'), dict)
            or not isinstance(baseline.get('worklog'), str)
            or type(state.get('blocks')) is not int or state['blocks'] < 0):
        raise ValueError('Invalid hook state; worklog enforcement could not be verified')
    return state


def write_state(path: Path, state: dict) -> None:
    """Atomically replace this session's marker; propagate storage failures."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(state, stream)
            stream.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
