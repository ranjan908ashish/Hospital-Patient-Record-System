# Hospital Patient Record Management System

from patient_manager import PatientManager
manager = PatientManager()
while True:

    print("\n================================")
    print(" HOSPITAL PATIENT RECORD SYSTEM")
    print("================================")

    print("1. Add New Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Delete Patient")
    print("5. Update Patient ")
    print("6. Add Medical Record")
    print("7. View Medical Records")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        manager.add_patient()

    elif choice == "2":
        manager.view_patients()

    elif choice == "3":
        manager.search_patient()

    elif choice == "4":
        manager.delete_patient()

    elif choice == "5":
        manager.update_patient()

    elif choice == "6":
        manager.add_medical_record()

    elif choice == "7":
        manager.view_medical_records()

    elif choice == "8":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")
