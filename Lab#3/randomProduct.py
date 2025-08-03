#Zach Brower    6/29/2025
#Lab 3
#pulling a random value from user input

import random

def random_product(numbers):
    product = 1
    for n in numbers:
       product *= n
    return product
   

def number(a, b, c):
    results = []
    for number in range(a):
        generated = (random.randrange(b, c))
        results.append(generated)
    return results

def main():
   a = int(input("Input an interger: "))
   b = int(input("Input an interger: "))
   c = int(input("Input an interger: "))
   ranges = number(a, b, c + 1)
   answer = random_product(ranges)
   print("Your random number is:", answer)
   
   

if __name__ == "__main__":
   main()