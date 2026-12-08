"""
Filename: datacleaner.py
Author: <Al Gburi, Osamah>
Created: <11/30/2026>
Instructor: Burgess
"""


raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]
booleans = []
numbers = []
strings = []

def lols():
    for item in range(len(raw_data)):
        if isinstance(raw_data[item],bool):
            booleans.append(raw_data[item])

        elif isinstance(raw_data[item],int):
            raw_data[item] = float(raw_data[item])
            numbers.append(raw_data[item])
        elif isinstance(raw_data[item],float):
            numbers.append(raw_data[item])
        elif isinstance(raw_data[item],str):
            str(item)
            strings.append(raw_data[item])
    print("Booleans:", booleans)
    print("Numbers:", numbers)
    print("Strings:", strings)


def main():
    print("This program cleans up data!")
    lols()

if __name__ == "__main__":
    main()