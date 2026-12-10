import pytest

from config import PUBLIC, HR, FINANCE, EXECUTIVE, ALL_LEVELS, ROLE_PERMISSIONS
from core.permissions import (
    get_allowed_levels,
    can_access,
    get_user_access_summary,
)


def test_anonymous_sees_only_public():
    assert get_allowed_levels("anonymous") == {PUBLIC}


def test_employee_sees_only_public():
    assert get_allowed_levels("employee") == {PUBLIC}


def test_hr_sees_public_and_hr():
    assert get_allowed_levels("hr") == {PUBLIC, HR}


def test_finance_sees_public_and_finance():
    assert get_allowed_levels("finance") == {PUBLIC, FINANCE}


def test_executive_sees_everything():
    assert get_allowed_levels("executive") == ALL_LEVELS


def test_unknown_role_falls_back_to_public():
    assert get_allowed_levels("hacker") == {PUBLIC}


@pytest.mark.parametrize(
    "role, classification, expected",
    [
        ("anonymous", PUBLIC, True),
        ("anonymous", HR, False),
        ("anonymous", FINANCE, False),
        ("anonymous", EXECUTIVE, False),
        ("employee", HR, False),
        ("hr", HR, True),
        ("hr", FINANCE, False),
        ("finance", FINANCE, True),
        ("finance", HR, False),
        ("finance", EXECUTIVE, False),
        ("executive", EXECUTIVE, True),
        ("executive", HR, True),
    ],
)
def test_can_access(role, classification, expected):
    assert can_access(role, classification) is expected


def test_only_executive_can_see_executive_level():
    for role, levels in ROLE_PERMISSIONS.items():
        if role != "executive":
            assert EXECUTIVE not in levels


def test_access_summary_is_sorted_list():
    summary = get_user_access_summary("executive")
    assert isinstance(summary, list)
    assert summary == sorted(summary)


def test_returned_set_is_a_copy():
    """Changing the result must not change the real permissions."""
    levels = get_allowed_levels("employee")
    levels.add(EXECUTIVE)
    assert get_allowed_levels("employee") == {PUBLIC}
