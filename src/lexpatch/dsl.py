"""Patch DSL. The LLM only ever emits these ops; it never writes law text."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Optional, Union


@dataclass
class Entry:
    """One serial-numbered row of a notification table."""
    serial: str
    fields: dict[str, str]
    history: list[str] = field(default_factory=list)  # amendment ids applied (proof chain)


@dataclass(frozen=True)
class Substitute:
    """For the words `old` in `field` of entry `serial`, substitute `new`."""
    serial: str
    field: str
    old: str
    new: str


@dataclass(frozen=True)
class Omit:
    """Omit entry `serial`."""
    serial: str


@dataclass(frozen=True)
class Insert:
    """Insert `entry` after serial `after` (None = at the start)."""
    entry_serial: str
    entry_fields: tuple[tuple[str, str], ...]
    after: Optional[str] = None


Op = Union[Substitute, Omit, Insert]


@dataclass(frozen=True)
class Amendment:
    id: str                      # e.g. "12/2019-Customs"
    effective: date
    ops: tuple[Op, ...]
    source_span: str = ""        # pointer to the gazette text the ops came from
