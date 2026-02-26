# My first Pythin project
import datetime

def greet(name):
    time = datetime.datetime.now()
    hour = time.hour

    if hour < 12:
        greeting = "Good morning"
    elif hour < 17:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"
    
    return f"{greeting},{name}!"

def main():
    name = input ("What is your name? ")
    message = greet(name)
    print(message)

main()


    
