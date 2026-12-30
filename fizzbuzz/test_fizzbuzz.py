from fizzbuzz import fizzbuzz

def test_1():
    assert fizzbuzz(1) == "1" #test_1 PASSED

def test_3_fizz():
    assert fizzbuzz(3) == "Fizz" #test_3 PASSED

def test_5_buzz ():
    assert fizzbuzz(5) == "Buzz" #test_5 PASSED 

def test_15_fizzbuzz():
    assert fizzbuzz(15) == "Fizzbuzz" #test_15 PASSED

def test_30_fizzbuzz():
    assert fizzbuzz(30) == "Fizzbuzz" # Alla 5 tester PASSED