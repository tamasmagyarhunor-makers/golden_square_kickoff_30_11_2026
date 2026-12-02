from lib.includes_todo import includes_todo
import pytest

# scenario 1
def test_includes_todo_gets_a_todo_string():
    assert includes_todo("#todo choosing a sport") == True

# scenario 2
def test_doesnt_include_todo_string():
    actual = includes_todo("buy sparking water")
    expected = False

    assert actual == expected

# scenario 3
def test_empty_string_passed_in_raises_valueerror():
    with pytest.raises(ValueError) as error:
        includes_todo("")
    
    actual = str(error.value)
    expected = "Text should not be empty!"

    assert actual == expected
