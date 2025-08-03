#Zach Brower    7/23/2025
#Lab 9

import pytest

# from myMath import add

# def test_add():
#     assert add(1, 2) == 3
#     assert add(-1, -1) == -2
#     assert add(0, 0) == 0

def add(a, b):
    #returns the sum of two numbers
    return a + b

# from myMath import subtract

# def test_subtract():
#     assert subtract(3, 2) == 1
#     assert subtract(2, 3) == -1
#     assert subtract(2, 2) == 0

def subtract(a, b):
    #returns the difference of two numbers
    return a - b

# from myMath import multiply

# def test_multiply():
#     assert multiply(1, 2) == 2
#     assert multiply(2, 1) == 2
#     assert multiply(2, 2) == 4
#     assert multiply(2, 0) == 0

def multiply(a, b):
    #return the multiplication of two numbers
    return a * b

# from myMath import divide

# def test_division():
#     assert divide(4, 2) == 2
#     assert divide(5, 2) == 2.5
#     assert divide(5, 1) == 5
#     assert divide(5, 0) == None

def divide(a, b):
    #Divides two numbers, returns an exception if zero was used
    try:
        return a / b
    except ZeroDivisionError:
        print("You can not divide by zero")
        return None
    

# from myMath import power

# def test_power():
#     assert power(2, 2) == 4
#     assert power(2, 3) == 8
#     assert power(2, 0) == 1
#     assert power(2, 1) == 2


def power(base, exponent):
    #Finds the answer of a number to an exponent
    return base ** exponent



# from myMath import factorial

# def test_factorial():
#     assert factorial(0) == 1
#     assert factorial(1) == 1
#     assert factorial(2) == 2
#     assert factorial(3) == 6
#     assert factorial(6) == 720
#     assert factorial(10) == 3628800
#     #assert factorial(-1) == ValueError
#     with pytest.raises(ValueError, match="Input cannot be negative"):
#         factorial(-1)


def factorial(n):
    #Returns the factorial of the given number.
    if n < 0:
        raise ValueError("Input cannot be negative")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# from myMath import is_prime

# def test_is_prime():
#     assert is_prime(1) == False
#     assert is_prime(2) == True
#     assert is_prime(17) == True
#     assert is_prime(0) == False
#     assert is_prime(-7) == False
#     assert is_prime(24) == False
#     assert is_prime(123456789) == False
#     assert is_prime(8011) == True



def is_prime(n):
    #Returns True if the number is prime, False otherwise.
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


# from myMath import sum_of_digits

# def test_sums_of_digits():
#     assert sum_of_digits(12345) == 15
#     assert sum_of_digits(0) == 0
#     assert sum_of_digits(1) == 1
#     assert sum_of_digits(10) == 1
#     assert sum_of_digits(-10) == -1



def sum_of_digits(n):
    #Returns the sum of digits of a number.
    if n < 0:
        return -sum(int(digit) for digit in str(abs(n)))
    else: 
        return sum(int(digit) for digit in str(n))
    


# from myMath import gcd

# def test_gcd():
#     assert gcd(1, 2) == 1
#     assert gcd(5, 10) == 5
#     assert gcd(9, 10) == 1
#     assert gcd(-9, 10) == 1
#     assert gcd(0, 10) == 10
#     assert gcd(0, 0) == "Undefined"


def gcd(a, b):
    #Returns the greatest common divisor of a and b. Returns "Undefined" if both integers are 0
    if a == 0 and b == 0:
        return "Undefined"
    while b != 0:
        a, b = b, a % b
    return a 


# from myMath import fib

# def test_fib():
#     assert fib(0) == 0
#     assert fib(1) == 1
#     assert fib(2) == 1
#     assert fib(3) == 2
#     assert fib(5) == 5
#     assert fib(6) == 8
#     assert fib(10) == 55
#     assert fib(14) == 377
#     assert fib(-1) == 1
#     assert fib(-3) == 2
#     assert fib(-4) == -3



def fib(n):
#Returns the nth Fibonacci number.
    if n == 0:
        return 0
    elif n <= 0:
        a, b = 0, 1
        for _ in range(2, abs(n) + 1):
        #return n
            a, b = b, a + b
        return (-1) ** (abs(n) + 1) * b
    elif n >= 1:
        a, b = 0, 1
        for _ in range(2, n+1):
            
            a, b = b, a + b
        return b
    


# from myMath import lcm

# def test_lcm():
#     assert lcm(1, 1) == 1
#     assert lcm(0, 0) == 0
#     assert lcm(0, 1) == 0
#     assert lcm(19, 20) == 380
#     assert lcm(20, 19) == 380



def lcm(a, b):
   #Returns the least common multiple of a and b.
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)



# from myMath import square_root

# def test_square_root():
#     assert square_root(121) == 11
#     assert square_root(1) == 1
#     assert square_root(0) == 0
#     assert square_root(-1) == "Square roots of negative real numbers do not exist"


def square_root(n):
    #eturns the square root of a number in the set of real numbers.
    if n < 0:
        return "Square roots of negative real numbers do not exist"
    return n ** 0.5


# from myMath import abs_diff

# def test_abs_diff():
#     assert abs_diff(5, 4) == 1
#     assert abs_diff(1, 0) == 1
#     assert abs_diff(0, 4) == 4 
#     assert abs_diff(0, 0) == 0



def abs_diff(a, b):
    #Returns the absolute difference between two numbers.
    result = a - b
    absoluteResult = abs(result)
    return absoluteResult


# from myMath import log

# def test_log():
#     assert log(100, 10) == 2
#     assert log(1000, 4) == 4.9828921423310435
#     with pytest.raises(ValueError, match="Logarithm undefined for non-positive values"):
#         log(-1, 4)
#     with pytest.raises(ValueError, match="Logarithm undefined for non-positive values"):
#         log(100, -10)


def log(a, base=10):
    #Returns the logarithm of a number to a specified base.
    import math
    if a <= 0 or base <= 0:
        raise ValueError("Logarithm undefined for non-positive values")
    return math.log(a, base) 




# from myMath import mod

# def test_mod():
#     assert mod(5, 2) == 1
#     assert mod(6, 2) == 0
#     assert mod(5, -2) == -1
#     assert mod(5, 0) == None



def mod(a, b):
    #Returns the modulus (remainder) of a divided by b, returns an exception if zero was used
    try:
        return a % b
    except ZeroDivisionError:
        print("You can not divide by zero")
        return None
    

# from myMath import mean

# def test_mean():
#     assert mean([1, 2, 3, 4, 5]) == 3
#     assert mean([-1, 2, 3, -4, 5]) == 1
#     assert mean([5, 3, 1, 2, 4]) == 3
#     assert mean([0, 1, 2, 3, 4]) == 2


def mean(numbers):
    #Returns the mean of a list of numbers.
    return sum(numbers) / len(numbers)


# from myMath import median

# def test_median():
#     assert median([0, 1, 2, 3, 4]) == 2
#     assert median([1, 2, 3, 4, 5]) == 3
#     assert median([-1, 2, 3, -4, 5]) == 2
#     assert median([-4, -1, 0, 2, 3, 5]) == 1
#     assert median([5, 3, 1, 2, 4]) == 3


def median(numbers):
    #Returns the median of a list of numbers.
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    if n % 2 == 0:
        return (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
    return sorted_numbers[n//2]


# from myMath import mode

# def test_mode():
#     assert mode([0, 2, 2, 2, 0, 5, 6, 7]) == [2]
#     assert mode([0, 2, -2, 2, 0, 5, 6, 7]) == [0, 2]
#     assert mode([0, -2, -2, -2, 0, 5, 6, 7]) == [-2]
#     assert sorted(mode([1, 1, 2, 2, 3, 3])) == [1, 2, 3]


def mode(numbers):
    #Returns the mode of a list of numbers (most frequent value).
    from collections import Counter
    counts = Counter(numbers)
    maxCount = max(counts.values())
    return [num for num, count in counts.items() if count == maxCount]


# from myMath import celsius_to_fahrenheit

# def test_celsius_to_fahrenheit():
#     assert celsius_to_fahrenheit(0) == 32
#     assert celsius_to_fahrenheit(-2) == 28.4
#     assert celsius_to_fahrenheit(100) == 212
#     assert celsius_to_fahrenheit(-48) == -54.400000000000006



def celsius_to_fahrenheit(celsius):
    #Converts Celsius to Fahrenheit.
    return (celsius * (9/5)) + 32



# from myMath import fahrenheit_to_celsius

# def test_fahrenheit_to_celsius():
#     assert fahrenheit_to_celsius(32) == 0
#     assert fahrenheit_to_celsius(-4) == -20
#     assert fahrenheit_to_celsius(100) == 37.77777777777778


def fahrenheit_to_celsius(fahrenheit):
    #Converts Fahrenheit to Celsius.
    return (fahrenheit - 32) / (9/5)


# from myMath import inverse

# def test_inverse():
#     assert inverse(2) == 0.5
#     assert inverse(-4) == -0.25
#     assert inverse(0) == None

def inverse(a):
    #Returns the multiplicative inverse of a number, returns an exception if zero was used
    try: 
        return 1 / a
    except ZeroDivisionError:
        print("You can not divide by zero")
    return None


# from myMath import triangular_number

# def test_riangular_number():
#     assert triangular_number(0) == 0
#     assert triangular_number(1) == 1
#     assert triangular_number(25) == 325
#     assert triangular_number(-1) == None
#     assert triangular_number(-25) == None

def triangular_number(n):
    #Returns the nth triangular number (sum of the first n positive integers). Returns None if negative.
    if n < 0:
        print("Triangular numbers are not defined for negative integers.")
        return None
    return n * (n + 1) // 2