"""Deterministic executor. Strict by design: any mismatch raises, nothing is 'fixed' silently."""
from __future__ import annotations

import copy
from datetime import date

from .dsl import Amendment, Entry, Insert, Omit, Op, Substitute


class PatchError(Exception):
    pass


def _find(entries: list[Entry], serial: str) -> int:
    for i, e in enumerate(entries):
        if e.serial == serial:
            return i
    raise PatchError(f"serial {serial!r} not found")


def apply_op(entries: list[Entry], op: Op, amendment_id: str) -> list[Entry]:
    out = copy.deepcopy(entries)
    if isinstance(op, Substitute):
        e = out[_find(out, op.serial)]
        text = e.fields.get(op.field)
        if text is None:
            raise PatchError(f"field {op.field!r} missing in serial {op.serial!r}")
        if text.count(op.old) != 1:
            raise PatchError(
                f"expected exactly one occurrence of {op.old!r} in serial {op.serial!r}, found {text.count(op.old)}"
            )
        e.fields[op.field] = text.replace(op.old, op.new)
        e.history.append(amendment_id)
    elif isinstance(op, Omit):
        del out[_find(out, op.serial)]
    elif isinstance(op, Insert):
        if any(e.serial == op.entry_serial for e in out):
            raise PatchError(f"serial {op.entry_serial!r} already exists")
        new = Entry(op.entry_serial, dict(op.entry_fields), [amendment_id])
        idx = 0 if op.after is None else _find(out, op.after) + 1
        out.insert(idx, new)
    else:  # pragma: no cover
        raise PatchError(f"unknown op {op!r}")
    return out


class Timeline:
    """Base text + dated amendments -> any as-of-date version, with a proof chain per entry."""

    def __init__(self, base: list[Entry], amendments: list[Amendment]):
        self.base = base
        self.amendments = sorted(amendments, key=lambda a: (a.effective, a.id))

    def as_of(self, d: date) -> list[Entry]:
        entries = copy.deepcopy(self.base)
        for a in self.amendments:
            if a.effective > d:
                break
            for op in a.ops:
                entries = apply_op(entries, op, a.id)
        return entries
