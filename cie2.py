import sys
if len(sys.argv) != 5:
    print("Error: enter name and internal marks 3 internal test marks.")
    print("Usage: python program.py <name> <mark1> <mark2> <mark3>")
else:
    name = sys.argv[1]
    mark1 = float(sys.argv[2])
    mark2 = float(sys.argv[3])
    mark3 = float(sys.argv[4])
    average = (mark1 + mark2 + mark3) / 3
    print("Student Name:", name)
    print("Average Internal Marks:", average)
