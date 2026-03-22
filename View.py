import pandas as pd
import numpy as np
import Student_Details
import Add
import Edit
import Delete
import Home

def search():
    opt=int(input(
        "you want to search by\n"
        "1 for roll no.\n"
        "2 for name\n"
        "any number to return to main menu\n"
        ))

    if opt==1:
        sch=int(input("enter the roll no. yo want="))
        print(Student_Details.df[Student_Details.df["Roll No"] == sch])
    elif opt==2:
        nae=input("enter the name you want to search=")
        while nae not in Student_Details.names_list:
            print("NAME NOT FOUND, PLEASE ENTER CORRECTLY")
            nae=input("enter the renter the name you want to search=")
        print(Student_Details.df[Student_Details.df["Name"] == nae])
    else:
        Home.Mainmenu()
   
