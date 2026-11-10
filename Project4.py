
classes = {}

def create_class():
    name = input("Enter the name of the class: ")
    max = int(input("Enter the max capacity of the class: "))

    classes[name] = {"capacity": max, "students": []}


def update_class():
    name = input("Which class would you like to update? ")

    while name not in classes:
        print("This class doesn't exist.")
        name = input("Which class would you like to update? ")

    choice = input("Would you like to update the class name or class capacity? Enter 'n' or 'c': ")

    if choice == "n":
        new_name = input("Enter the new name: ")
        classes[new_name] = classes[name]
        del classes[name]

    if choice == "c":
        new_max = int(input("Enter the new class capacity: "))

        while new_max < len(classes[name]["students"]):
            print("The new max is less than the number of students in this class.")
            new_max = int(input("Enter the new class capacity: "))

        classes[name]["capacity"] = new_max


def delete_class():
    name = input("Which class would you like to delete?")

    while name not in classes:
        print("This class doesn't exist")
        name = input("Which class would you like to delete?")

    del classes[name]


def print_roster():
    name = input("Which class would you like to see the roster of?")

    while name not in classes:
        print("This class doesn't exist")
        name = input("Which class would you like to see the roster of?")

    roster = classes[name]["students"]

    for s in roster:
        print(s)


def enroll_student():
    name = input("Enter the name of the student")
    class_name = input("Which class would you like to enroll the student in? : ")

    while class_name not in classes:
        print("This class doesn't exist")
        class_name = input("Which class would you like to enroll the student in? : ")

    already_enrolled = False

    for s in classes[class_name]["students"]:
        if name.lower() == s.lower():
            already_enrolled = True

    if already_enrolled:
        print("This student is already enrolled.")

    elif len(classes[class_name]["students"]) >= classes[class_name]["capacity"]:
        print("This class is full.")

    else:
        classes[class_name]["students"].append(name)
        print("Successfully enrolled.")


def print_student_classes():
    name = input("Enter the name of the student")
    student_classes = []

    for c in classes:
        for s in classes[c]["students"]:
            if name.lower() == s.lower():
                student_classes.append(c)

    print(f"Here are the classes {name} is in: ")

    for cl in student_classes:
        print(cl)


def unenroll():
    name = input("Enter the name of the student: ")
    class_name = input("Enter the name of the class you would like to unenroll from: ")

    while class_name not in classes:
        print("That class doesn't exist")
        class_name = input("Enter the name of the class you would like to unenroll from: ")

    student_found = False

    for s in classes[class_name]["students"]:
        if name.lower() == s.lower():
            student_found = True

    if student_found == False:
        print(f"{name} is not in that class")
    else:
        for s in classes[class_name]["students"]:
            if name.lower() == s.lower():
                classes[class_name]["students"].remove(s)
                print("Student unenrolled")
                break


def administrator_mode():
    choice = int(input("Would you like to 1. Create a class, 2. Update a class, 3. Delete a class, 4. Print a class roster? Enter number:  "))

    while choice != 1 and choice != 2 and choice != 3 and choice != 4:
        print("Please choose one of the numbers mentioned.")
        choice = int(input("Would you like to 1. Create a class, 2. Update a class, 3. Delete a class, 4. Print a class roster? Enter number:  "))

    if choice == 1:
        create_class()
    elif choice == 2:
        update_class()
    elif choice == 3:
        delete_class()
    elif choice == 4:
        print_roster()


def student_mode():
    choice = int(input("Would you like to 1. Enroll in a class, 2. Print the classes you're in, or 3. Un-enroll from a class. Enter number:  "))

    while choice != 1 and choice != 2 and choice != 3:
        print("Please choose one of the numbers mentioned above")
        choice = int(input("Would you like to 1. Enroll in a class, 2. Print the classes you're in, or 3. Un-enroll from a class. Enter number:  "))

    if choice == 1:
        enroll_student()
    elif choice == 2:
        print_student_classes()
    elif choice == 3:
        unenroll()


# MAIN MENU

choice = ""

while choice != "e":

    choice = input("Would you like to be in Administrator Mode or Student Mode? Enter 'a' or 's', or 'e' to exit: ")

    if choice == 'a':
        administrator_mode()

    elif choice == 's':
        student_mode()

    elif choice == 'e':
        print("")

    else:
        print("Enter 'a', 's', or 'e': ")


