import pandas as pd
import numpy as np




df = pd.read_excel("CLASS.xlsx", sheet_name="Student Details")



column_names = list(df.columns)

names_list = list(df.Name)
Roll_list = list(df['Roll No.'])
class_list= list(df.Class)
contact_list=list(df['Contact No.'])
Email_list= list(df.Email)



