import Student_Details
import pandas as pd
import numpy as np
import Authentication


def Mainmenu():
    print("what do you want to do?")
    home = int(input(
        "choose 1 to add entries\n"
        "choose 2 to edit any entries\n"
        "choose 3 to view student details\n"
        "choose 4 to delete any entries\n"
        "choose 5 to exit\n"
        ))
    return 0



def add():
    names = []
    rolls = []
    sections = []
    contacts = []
    emails = []

    try:
        n = int(input("Enter the number of entries you want to add = "))
    except ValueError:
        print("Invalid number.")
        return

    for _ in range(n):

        name = input("Enter the full name of the student = ")
        names.append(name)

        roll = int(input("Enter the roll no = "))
        while roll in Student_Details.df["Roll No."].values:
                roll = int(input("Roll number already exists! Enter a different roll no = "))
        rolls.append(roll)

        sect = input("Enter the section A or B = ").upper()
        while sect not in ["A", "B"]:
                sect = input("Enter a valid section (A or B) = ").upper()
        sections.append(sect)

        ct = input("Enter your contact number = ")
        while not (ct.isdigit() and len(ct) == 10):
            ct = input("Enter contact number again (10 digits) = ")
        contacts.append(ct)

        email = input("Enter your email = ")
        emails.append(email)

    new_rows = pd.DataFrame({
        "Name": names,
        "Roll No.": rolls,
        "Class": sections,
        "Contact No.": contacts,
        "Email": emails
    })

    Student_Details.df = pd.concat(
            [Student_Details.df, new_rows],
            ignore_index=True
        )

    print("\nStudent(s) added successfully!")
    print(Student_Details.df)



def edit():

    if Student_Details.df.empty:
        print("No data available. Please add entries first.")
        return

    c = int(input(
        "enter 1 for changing a single column name\n"
        "enter 2 for changing all column name\n"
        "enter 3 for changing a single row value\n"
        "enter any number return to mainmenu\n="
    ))

    if c == 1:
        oc = input("enter the column name you want to change = ")

        while oc not in Student_Details.column_names:
             oc = input("enter the valid column name = ")

        nc = input("enter the new column name = ")

        Student_Details.df.rename(columns={oc: nc}, inplace=True)
        print(Student_Details.df.to_string(index=False))

    elif c == 2:
        ncn = input("enter the new column names separated by a comma = ").split(",")

        if len(ncn) == len(Student_Details.df.columns):
            Student_Details.df.columns = ncn
            print(Student_Details.df.to_string(index=False))
        else:
             print("Number of columns does not match")

    elif c == 3:
        pk = int(input("Enter the roll no of the student = "))
        ck = input("enter the column name in which you want to edit = ")

        while ck not in Student_Details.column_names:
             ck = input("enter the valid column name = ")

        if pk in Student_Details.df["Roll No"].values:
            new = input("enter the new value = ")
            while new in Student_Details.Roll_list :
                new = int(input("Roll number already exists! Enter a different roll no = "))
            Student_Details.df.loc[Student_Details.df["Roll No"] == pk, ck] = new
            print(Student_Details.df.to_string(index=False))
        else:
            print("Roll number not found")

    else:
        return Mainmenu()
        

def delete():
    opt1=int(input(
            "press 1 for deleting a whole column\n"
            "press 2 for deleting a single row value\n"
            "press 3 for deleting whole row\n"
            "press any number return to mainmenu\n="
        ))
    if opt1==1:

        cdel=input("enter the column name you want to delete=")
        while cdel not in Student_Details.column_names:
            cdel= input("enter the valid column name = ")
        Student_Details.df.drop(columns=[cdel], inplace=True)
        print(Student_Details.df)

    elif opt1==2:

        rdel=int(input("enter the roll no of student="))
        det= input("enter the column name now=")
        while det not in Student_Details.column_names:
            det= input("enter the valid column name = ")
        Student_Details.df.loc[rdel, det] = np.nan
        print(Student_Details.df)
        
    elif opt1==3:
        rn=int(input("enter the roll no. where you want to delete the whole student details="))
        Student_Details.df.drop(Student_Details.df[Student_Details.df["Roll No."] == rn].index, inplace=True)
        print(Student_Details.df)

    else:
        Mainmenu()
   

def search():
    opt=int(input(
        "you want to search by\n"
        "1 for roll no.\n"
        "2 for name\n"
        "any number to return to main menu\n"
        ))

    if opt==1:
        sch=int(input("enter the roll no. yo want="))
        print(Student_Details.df[Student_Details.df["Roll No."] == sch])
    elif opt==2:
        nae=input("enter the name you want to search=")
        while nae not in Student_Details.names_list:
            print("NAME NOT FOUND, PLEASE ENTER CORRECTLY")
        nae=input("enter the renter the name you want to search=")
        print(Student_Details.df[Student_Details.df["Name"] == nae])
    else:
        Mainmenu()
   

if Authentication.login==1:
    option1 = Mainmenu()
    match option1:
        case 1:
            add()
            Student_Details.df.to_excel("CLASS.xlsx", sheet_name="Student Details", index=False)
        case 2:
            edit()
            Student_Details.df.to_excel("CLASS.xlsx", sheet_name="Student Details", index=False)
        case 3:
            search()
            Student_Details.df.to_excel("CLASS.xlsx", sheet_name="Student Details", index=False)
        case 4:
            delete()
            Student_Details.df.to_excel("CLASS.xlsx", sheet_name="Student Details", index=False)
        case _:
            print("Invalid option")

       

        