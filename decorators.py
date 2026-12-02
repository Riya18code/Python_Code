#A decorator is a function that adds extra functionality to another function without modifying its original code.

def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def welcome():
    print("Welcome to Python!")


welcome()