import math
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

    # Reads input file
    with open(Location,"r") as file:
        # Holds the title for future use
        title = file.readline()
        lines = file.readlines()
        large_file = []
        small_file = []
        #random.shuffle(lines)
        target_1 = []
        target_0 = []
        # Splits file into target catagories
        for i in range(len(lines)):
            if lines[i].strip()[-1] == "0":
                target_0.append(lines[i])
            else:
                target_1.append(lines[i])
        print("Target 0:", len(target_0))
        print("Target 1:", len(target_1))
        # Shuffle the target files
        random.shuffle(target_1)
        random.shuffle(target_0)

        # get target's 80 mark.
        # TODO Check if this spliting is correct.
        target_1_80 = math.ceil((len(target_1)/5) * 4)
        target_0_80 = math.ceil((len(target_0)/5) * 4)

        # Put targets into large and small file.
        for i in range(target_1_80):
            large_file.append(target_1[i])
        for i in range(target_0_80):
            large_file.append(target_0[i])

        for i in range(len(target_1) - target_1_80):
            small_file.append(target_1[i])
        for i in range(len(target_0) - target_0_80):
            small_file.append(target_0[i])
    # Shuffle the large and small files
    random.shuffle(large_file)
    random.shuffle(small_file)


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