import pandas as pd
import numpy as np

print("what do you want to do?")

data = pd.DataFrame()


def Mainmenu():
    menu_choice = int(input(
        "choose 1 to add entries\n"
        "choose 2 to edit any entries\n"
        "choose 3 to view student details\n"
        "choose 4 to delete any entries\n"
        "choose 5 to exit\n="
    ))
    return menu_choice


def add():
    global data

    roll_numbers = []
    names = []
    sections = []

    entry_count = int(input("enter the number of entries you want to add = "))

    for i in range(entry_count):
        roll_no = int(input("enter the roll no = "))
        roll_numbers.append(roll_no)

        student_name = input("enter the full name of the student = ")
        names.append(student_name)

        section = input("enter the section A or B = ").upper()
        while section not in ["A", "B"]:
            section = input("enter the valid section please = ").upper()
        sections.append(section)

    data = pd.DataFrame({
        "Roll No": roll_numbers,
        "Name": names,
        "Section": sections
    })

    print(data)


def edit():
    global data

    if data.empty:
        print("No data available. Please add entries first.")
        return

    edit_choice = int(input(
        "press 1 for changing a single column name\n"
        "press 2 for changing all column name\n"
        "press 3 for changing a single row value\n"
        "press any number return to mainmenu\n="
    ))

    column_names = list(data.columns)

    if edit_choice == 1:
        old_column_name = input("enter the column name you want to change = ")
        while old_column_name not in column_names:
            old_column_name = input("enter the valid column name = ")

        new_column_name = input("enter the new column name = ")
        data.rename(columns={old_column_name: new_column_name}, inplace=True)
        print(data)

    elif edit_choice == 2:
        new_column_names = input(
            "enter the new column names separated by a comma = "
        ).split(",")

        if len(new_column_names) == len(data.columns):
            data.columns = new_column_names
            print(data)
        else:
            print("Number of columns does not match")

    elif edit_choice == 3:
        roll_no = int(input("Enter the roll no of the student = "))
        column_name = input("enter the column name in which you want to edit = ")

        while column_name not in column_names:
            column_name = input("enter the valid column name = ")

        if roll_no in data["Roll No"].values:
            new_value = input("enter the new value = ")
            data.loc[data["Roll No"] == roll_no, column_name] = new_value
            print(data)
        else:
            print("Roll number not found")


def search():
    if data.empty:
        print("No data available.")
        return

    search_choice = int(input(
        "you want to search by\n"
        "1 for roll no.\n"
        "2 for name\n"
        "any number to return to main menu\n"
    ))

    if search_choice == 1:
        roll_no = int(input("enter the roll no you want = "))
        print(data[data["Roll No"] == roll_no])

    elif search_choice == 2:
        student_name = input("enter the name you want to search = ")
        if student_name in data["Name"].values:
            print(data[data["Name"] == student_name])
        else:
            print("NAME NOT FOUND")


def delete():
    global data

    if data.empty:
        print("No data available.")
        return

    column_names = list(data.columns)

    delete_choice = int(input(
        "press 1 for deleting a whole column\n"
        "press 2 for deleting a single row value\n"
        "press 3 for deleting whole row\n"
        "press any number return to mainmenu\n="
    ))

    if delete_choice == 1:
        column_name = input("enter the column name you want to delete = ")
        while column_name not in column_names:
            column_name = input("enter the valid column name = ")

        data.drop(columns=[column_name], inplace=True)
        print(data)

    elif delete_choice == 2:
        roll_no = int(input("enter the roll no of student = "))
        column_name = input("enter the column name now = ")

        while column_name not in column_names:
            column_name = input("enter the valid column name = ")

        data.loc[data["Roll No"] == roll_no, column_name] = np.nan
        print(data)

    elif delete_choice == 3:
        roll_no = int(input(
            "enter the roll no where you want to delete the whole student details = "
        ))
        data.drop(data[data["Roll No"] == roll_no].index, inplace=True)
        print(data)


# -------- MAIN LOOP --------
while True:
    main_choice = Mainmenu()

    if main_choice == 1:
        add()
    elif main_choice == 2:
        edit()
    elif main_choice == 3:
        search()
    elif main_choice == 4:
        delete()
    elif main_choice == 5:
        print("Exiting program...")
        break
