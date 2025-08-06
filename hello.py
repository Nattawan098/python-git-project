import datetime
import config

def say_hello(name):
    now = detetime.datetime.now()
    print(f"Hello,{name}frpm {config.APP_NAME}!")
    print(f"Today is {now.strftime('%Y-%m-%d')}.")

def greet_user():
    name = input("Please enter your name: ")
    say_hello(name)
if __name__ == "__main__":
    greet_user()