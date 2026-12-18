
import random


def fizzbuzz(number):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)

numbers = [random.randint(1, 100) for i in range(15)]

for number in numbers:
    fizzbuzz(number)