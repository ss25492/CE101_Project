import csv
import random
import sys
"""Data-Splitinator
    By Callum Staras
    
    Splints data from a given input file in two cvs files output into main
    Can take in a seed number if given.
"""

def main():
    if len(sys.argv) == 1:
        print("Please enter the location of the file you want to split.")
        exit(1)
    elif len(sys.argv) == 2:
        Location = find_file(sys.argv[1])
        pass
    elif len(sys.argv) == 3:
        # File location , then seed.
        Location = find_file(sys.argv[1])
        random.seed(sys.argv[2])
        pass
    else:
        print("Too many argument, only one or two args please.")

    with open(Location,"r") as file:
        title = file.readline()
        lines = file.readlines()
        large = (len(lines) // 5)* 4
        large_file = []
        small_file = []
        random.shuffle(lines)
        for i in range(large):
            large_file.append(lines[i])
        for i in range(len(lines)- large):
            small_file.append(lines[large + i])
    with open("./Input/heart80.csv","w") as file:
        file.write(title)
        for line in large_file:
            file.write(line)
    with open("./Input/heart20.csv","w") as file:
        file.write(title)
        for line in small_file:
            file.write(line)
    print("Done!")

def find_file(location):
    try:
        with open(location,"r") as f:
            pass
        return location
    except FileNotFoundError:
        print("Error: File not found, Try again.")
        exit(2)


if __name__ == "__main__":
    main()