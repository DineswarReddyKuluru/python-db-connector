from admin_features import add_student, get_student, update_student, delete_student,task_upload,recorded_video_upload
def admin():
    print("Welcome, Admin!")
    # Admin functionalities would go here
    print("1.Add Student")
    print("2.Get Student")
    print("3.Update Student")
    print("4.Delete Student")
    print("5.Task Upload")
    print("6.Recorded Video Upload")
    choice = input("Select an option (1-6): ")
    if choice == '1':
        add_student()
    elif choice == '2':
        get_student()   
    elif choice == '3':
        update_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        task_upload()
    elif choice == '6':
        recorded_video_upload()
    else:
        print("Invalid choice. Please select a valid option.")

    