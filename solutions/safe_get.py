import inspect
from typing import Iterable
from copy import deepcopy

def safe_get(d, path, default = None):
    g_item_attr = getattr(d, "__getitem__", '')

    if not inspect.isbuiltin(g_item_attr):
        raise ValueError("'d' argument must have '__getitem__' method")
    if not isinstance(path, Iterable):
        raise ValueError("'path' argument must be an iterable")

    ret = deepcopy(d)
    for item in path:
        exc = (KeyError, IndexError)
        try:
            ret = ret[item]
        except exc:
            return default

    return ret

if __name__ == "__main__":
    print(safe_get({"a": 1}, ["b"]))