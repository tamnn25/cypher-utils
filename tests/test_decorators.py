# tests/test_decorators.py
from cypher_utils.decorators import log_function

@log_function
def add(a, b):
    return a + b

def test_add(caplog):
    result = add(3, 4)
    assert result == 7
    assert "Entering add" in caplog.text
    assert "Exiting add" in caplog.text
