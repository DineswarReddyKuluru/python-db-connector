from admin import admin
from student import student
print("1.Admin")
print("2.Student")
role = input("Select your role (1 or 2): ")
if role == '1':
    print("You have accessed the admin panel.")
    admin()
elif role == '2':
    print("You have accessed the student panel.")
    student()
    # Student functionalities would go here
else:
    print("Invalid selection. Please choose 1 or 2.")