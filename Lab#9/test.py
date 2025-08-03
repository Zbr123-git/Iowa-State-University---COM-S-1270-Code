# def log(a, base=10):
#     """
#     Returns the logarithm of a number to a specified base.
#     """
#     import math
#     if a <= 0:
#         raise ValueError("Logarithm undefined for non-positive values")
#     return math.log(a, base) 


# answer = log(1000, 4)
# print(answer)




# def celsius_to_fahrenheit(celsius):
#     """
#     Converts Celsius to Fahrenheit.
#     """
#     return (celsius * (9/5)) + 32

# answer = celsius_to_fahrenheit(-48)
# print(answer)







def fahrenheit_to_celsius(fahrenheit):
    """
    Converts Fahrenheit to Celsius.
    """
    return (fahrenheit - 32) / (9/5)

answer = fahrenheit_to_celsius(100)
print(answer)