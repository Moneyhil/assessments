#### Time/ALarm ####
#Use time, datetime, and os:


#Allow a user to set a timer or an alarm.
#When time is up, play a sound or display a message.

import time

def timer(seconds):
    print(f"Set your timer for {seconds} seconds...")
    time.sleep(seconds)
    print(" Time is up!!")

try:
    seconds = int(input("Enter your time for timer (in seconds): "))
    if seconds < 0:
        raise ValueError("Time cannot be negative!")
except ValueError as e:
    print(f" Invalid input: {e}")
else:
    timer(seconds)

#### Birthday COunt ####
#Use datetime:


#• Ask the user for their birthdate.
#• Print how many days are left until their next birthday.


import datetime

try:
    birth_input = input("Enter your birth date (YYYY-MM-DD): ").strip()

    
    if not birth_input:
        raise ValueError("Input cannot be empty!")

    
    birth = datetime.datetime.strptime(birth_input, "%Y-%m-%d").date()

    today = datetime.date.today()

    
    if birth > today:
        raise ValueError("Birth date cannot be in the future.")


    next_birthday = birth.replace(year=today.year)
    if next_birthday < today:
        next_birthday = next_birthday.replace(year=today.year + 1)


    days_left = (next_birthday - today).days
    print(f"Days left for your next birthday: {days_left}")

except ValueError as ve:
    print(f"Value Error: {ve}")

except OverflowError:
    print("Error: Date is out of allowed range.")

except TypeError:
    print("Error: Invalid type provided.")

except Exception as e:
    print(f"An unexpected error occurred: {e}")



#### Directory Tree Viewer ####
#Use only built-in Python modules like os, sys

#Accept a directory path as a command-line argument and recursively list:

#• All folders and files within the given directory.
#• Use indentation or special characters (e.g., |,-and | ) to show hierarchy levels like tree.

import os

def show_tree(path, space=""):

    try:
        items = os.listdir(path)
    except PermissionError:
        print(space + "Access Denied!")
        return

    for item in items:
        full_path = os.path.join(path, item)
        print(space + "|-- " + item)
        if os.path.isdir(full_path):
            show_tree(full_path, space + "    ")

folder_path = input("Enter the folder path: ")


if not os.path.exists(folder_path):
    print(" The given path does not exist!")
else:
    print("\n Directory Tree for:", folder_path)
    show_tree(folder_path)

#### command line temperature converter ####
"""Use the following built-in modules:

• sys – to handle invalid inputs or exit early with error messages.
• any other you feel suitable.

Implement a function convert_temperature(from_scale, to_scale, value) that returns the converted temperature.


Accept user input from the command line using flags:


• --from (source scale: c, f, k)
• --to (target scale: c, f, k)
• --value (numeric temperature value)


Give a well-formatted result"""
def convert_temperature(f, t, v):
    f, t = f.upper(), t.upper()
    
    # Convert source to Celsius
    if f == 'C':
        c = v
    elif f == 'F':
        c = (v - 32) * 5/9
    elif f == 'K':
        c = v - 273.15
    else:
        return None  
    if t == 'C':
        return c
    elif t == 'F':
        return (c * 9/5) + 32
    elif t == 'K':
        return c + 273.15
    else:
        return None 

while True:
    f = input("Enter source scale (c, f, k): ").strip().lower()
    if f in ['c', 'f', 'k']:
        break
    print(" Invalid source scale! Only c, f, or k are allowed.")
while True:
    t = input("Enter target scale (c, f, k): ").strip().lower()
    if t in ['c', 'f', 'k']:
        break
    print(" Invalid target scale! Only c, f, or k are allowed.")


while True:
    try:
        v = float(input("Enter temperature value: "))
        break
    except ValueError:
        print(" Invalid temperature value! Please enter a number.")

r = convert_temperature(f, t, v)
print(f"\n Conversion Result:")
print(f"{v}°{f.upper()} = {r:.2f}°{t.upper()}")

