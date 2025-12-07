import pytest
from app import add

def test_add():
    assert add(3, 2) == 5
    assert add(-1, 2) == 1  