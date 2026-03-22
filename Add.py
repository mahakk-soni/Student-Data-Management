import pandas as pd
import Student_Details
if __name__=="__main__":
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
            while roll in Student_Details.df["Roll No"].values:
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