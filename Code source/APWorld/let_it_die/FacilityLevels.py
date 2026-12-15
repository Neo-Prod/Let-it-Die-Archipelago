"""Set only KC-safe/Lithium-tank levels on the dedicated AP save before load."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import tempfile

from .SaveFile import LetItDieSaveError, build_brg_save_bytes, read_brg_save

LEVEL = 50
FIELDS = ('safe_level', 'spirit_tank_level')


def apply_facility_levels(save_path: str | Path, *, slot_directory: str | Path) -> bool:
    """One-time, backed-up update; unchanged saves are never rewritten."""
    path = Path(save_path).resolve(strict=True)
    directory = Path(slot_directory).resolve(strict=True)
    if (path.parent != directory or path.name != 'brggame.sav'
            or directory.parent.name != 'slots' or path.stat().st_nlink != 1):
        raise ValueError('Facility levels require an unshared dedicated AP slot save.')

    original = path.read_bytes()
    root = read_brg_save(path).root
    soul = root.get('soul')
    if not isinstance(soul, dict) or any(type(soul.get(key)) is not int for key in FIELDS):
        raise LetItDieSaveError('AP save facility levels are missing or malformed.')
    if all(soul[key] == LEVEL for key in FIELDS):
        return False

    for key in FIELDS:
        soul[key] = LEVEL
    updated = build_brg_save_bytes(root)
    digest = hashlib.sha256(original).hexdigest()
    backup = directory / f'brggame.facilities_r389_{digest}.bak'
    if backup.exists():
        if backup.read_bytes() != original:
            raise LetItDieSaveError('Existing facility-level backup does not match the AP save.')
    else:
        with backup.open('xb') as stream:
            stream.write(original)
            stream.flush()
            os.fsync(stream.fileno())

    descriptor, temporary_name = tempfile.mkstemp(prefix='.facility-levels-', suffix='.tmp', dir=directory)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(updated)
            stream.flush()
            os.fsync(stream.fileno())
        if read_brg_save(temporary).root != root:
            raise LetItDieSaveError('Facility-level save verification failed before replacement.')
        if path.read_bytes() != original:
            raise LetItDieSaveError('AP save changed during facility-level preparation; replacement refused.')
        os.replace(temporary, path)
        if path.read_bytes() != updated:
            raise LetItDieSaveError('Facility-level save readback failed after replacement.')
    finally:
        if temporary.exists():
            temporary.unlink()
    return True
