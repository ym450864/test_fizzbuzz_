from fizzbuzz import fizzbuzz

def test_1():
    assert fizzbuzz(1) == "1" #test_1 GRÖNT

def test_3_fizz():
    assert fizzbuzz(3) == "Fizz"

def test_5_buzz ():
    assert fizzbuzz(5) == "Buzz"

def test_15_fizzbuzz():
    assert fizzbuzz(15) == "Fizzbuzz"