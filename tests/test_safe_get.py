import pytest

from solutions.safe_get import safe_get

BASE_OBJ = {"a": {"b": [(0,),  (1,)]}}

@pytest.mark.parametrize(
    "d, path, default, expected",
    [
        (BASE_OBJ, ["a", "b", 1, 0], "lol", 1),
        (BASE_OBJ, ["a", "b", 1, 1], "lol", "lol"),
        (BASE_OBJ, ["b", "b", 1, 1], None, None),
    ]
)
def test_success(d, path, default, expected):
    assert safe_get(d, path, default) == expected

@pytest.mark.parametrize(
    "d, path, default, exc",
    [
        (123, [], None, ValueError),
        ([0, 1], 12, None, ValueError),
        ({"1": 2}, [ ["1"] ], None, TypeError),
    ]
)
def test_failure(d, path, default, exc):
    with pytest.raises(exc):
        safe_get(d, path, default)