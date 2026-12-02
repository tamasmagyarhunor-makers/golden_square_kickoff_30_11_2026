from lib.includes_todo import includes_todo, ValueErrorForNathan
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
    # 18: when running pytest here, a ValueErrorForNathan should be raised
    # 18 continue: and it should be assigned to the variable called error
    with pytest.raises(ValueErrorForNathan) as error:
        # this line SHOULD trigger the ValueErrorForNathan*
        includes_todo("")
    
    # we have to access the error message on the error object, by calling error.value 
    # and casting it to a string 
    actual = str(error.value)
    
    expected = "Text should not be empty!"

    assert actual == expected
