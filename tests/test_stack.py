import pytest
from src.stack import Stack

def test_push_pop():
    s = Stack()
    s.push(10)
    s.push(20)
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty()

def test_pop_empty():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()