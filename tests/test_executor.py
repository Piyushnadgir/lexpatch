from datetime import date

import pytest

from lexpatch import Amendment, Entry, Insert, Omit, PatchError, Substitute, Timeline


def base():
    return [
        Entry("1", {"goods": "Cotton", "rate": "5%"}),
        Entry("2", {"goods": "Silk", "rate": "10%"}),
    ]


def test_substitute_and_proof_chain():
    a = Amendment("A/2019", date(2019, 4, 1), (Substitute("1", "rate", "5%", "7.5%"),))
    t = Timeline(base(), [a])
    e = t.as_of(date(2019, 4, 1))[0]
    assert e.fields["rate"] == "7.5%"
    assert e.history == ["A/2019"]


def test_as_of_before_effective_date_is_unchanged():
    a = Amendment("A/2019", date(2019, 4, 1), (Omit("2"),))
    t = Timeline(base(), [a])
    assert len(t.as_of(date(2019, 3, 31))) == 2
    assert len(t.as_of(date(2019, 4, 1))) == 1


def test_insert_after():
    a = Amendment("B/2020", date(2020, 1, 1), (Insert("1A", (("goods", "Jute"), ("rate", "2%")), after="1"),))
    out = Timeline(base(), [a]).as_of(date(2020, 1, 1))
    assert [e.serial for e in out] == ["1", "1A", "2"]


def test_amendments_apply_in_date_order():
    a1 = Amendment("late", date(2021, 1, 1), (Substitute("1", "rate", "7.5%", "9%"),))
    a2 = Amendment("early", date(2019, 4, 1), (Substitute("1", "rate", "5%", "7.5%"),))
    out = Timeline(base(), [a1, a2]).as_of(date(2022, 1, 1))
    assert out[0].fields["rate"] == "9%"
    assert out[0].history == ["early", "late"]


def test_strict_failure_on_missing_text():
    a = Amendment("bad", date(2019, 1, 1), (Substitute("1", "rate", "99%", "1%"),))
    with pytest.raises(PatchError):
        Timeline(base(), [a]).as_of(date(2019, 1, 1))


def test_base_is_never_mutated():
    b = base()
    Timeline(b, [Amendment("A", date(2019, 1, 1), (Omit("1"),))]).as_of(date(2019, 1, 1))
    assert len(b) == 2
