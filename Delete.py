import pandas as pd
import numpy as np
import Student_Details
import Add
import Edit
import Home 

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
        Student_Details.df.drop(Student_Details.df[Student_Details.df["Roll No"] == rn].index, inplace=True)
        print(Student_Details.df)

    else:
        Home.Mainmenu()
   