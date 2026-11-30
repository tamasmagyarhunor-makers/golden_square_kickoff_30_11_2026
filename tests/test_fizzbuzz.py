from lib.fizzbuzz import fizzbuzz

# fizzbuzz
# any number divisible by 3 should return Fizz
# any number divisible by 5 should return Buzz
# any number divisible by both 3 and 5 should return FizzBuzz
# any other number (not divisible by any of the above) should return number


# fizzbuzz(3) => 'Fizz'
def test_fizzbuzz_with_3_returns_fizz():
    # scenario / setup / scene / action
    actual = fizzbuzz(3)

    # expectation / result
    expected = 'Fizz'
    
    # assertion
    assert actual == expected

# fizzbuzz(6) => 'Fizz'
def test_fizzbuzz_with_6_returns_fizz():
    # scenario / setup / scene / action
    actual = fizzbuzz(6)

    # expectation / result
    expected = 'Fizz'
    
    # assertion
    assert actual == expected

# fizzbuzz(5) => 'Buzz'
def test_fizzbuzz_with_5_returns_buzz():
    actual = fizzbuzz(5)

    expected = 'Buzz'

    assert actual == expected

# fizzbuzz(10) => 'Buzz'
def test_fizzbuzz_with_10_returns_buzz():
    actual = fizzbuzz(10)

    expected = 'Buzz'

    assert actual == expected

# fizzbuzz(15) => 'FizzBuzz'
def test_fizzbuzz_with_15_returns_fizzbuzz():
    actual = fizzbuzz(15)

    expected = 'FizzBuzz'

    assert actual == expected

# fizzbuzz(30) => 'FizzBuzz'
def test_fizzbuzz_with_30_returns_fizzbuzz():
    actual = fizzbuzz(30)

    expected = 'FizzBuzz'

    assert actual == expected

# fizzbuzz(2) => 2
def test_fizzbuzz_with_2_returns_2():
    actual = fizzbuzz(2)

    expected = 2

    assert actual == expected

# fizzbuzz(4) => 4
def test_fizzbuzz_with_4_returns_4():
    actual = fizzbuzz(4)

    expected = 4

    assert actual == expected
