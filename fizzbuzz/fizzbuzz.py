def fizzbuzz(n):
    if n % 15 == 0:
        return "Fizzbuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    return str(n)

if __name__ == "__main___":
    print('\n'.join(fizzbuzz(i) for i in range(1, 101)))
