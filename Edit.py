import pandas as pd
import numpy as np
import Student_Details
import Add
import Delete
import Home 
if __name__=="__main__":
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
            return Home.Mainmenu()
        