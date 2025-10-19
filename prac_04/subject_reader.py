"""
CP1404 Practical
Data file -> lists program
"""

FILENAME = "subject_data.txt"


def main():
    """Get data from external file and display it"""
    data = get_data()
    # print(data)
    print_data(data)


def get_data():
    """Read data from file formatted like: subject,lecturer,number of students"""
    subjects = []
    input_file = open(FILENAME)
    for line in input_file:
        print(line)
        print(repr(line))
        line = line.strip()
        parts = line.split(',')
        print(parts)
        parts[2] = int(parts[2])
        print(parts)
        subjects.append(parts)
        print("----------")
    input_file.close()
    return subjects


def print_data(data):
    for subject in data:
        print(f"{subject[0]} is taught by {subject[1]} and has {subject[2]} students")


main()
