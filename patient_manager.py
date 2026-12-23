import csv
import os
from patient import Patient, MedicalRecord 
class PatientManager:

    def __init__(self):
        self.patients = []
        self.medical_records = []
        self.load_patients()
        self.load_medical_records()

    # 1. Add New Patient
    def add_patient(self):

        print("\n--- ADD NEW PATIENT ---")

        patient_id = input("Enter Patient ID: ")

        # Check duplicate ID
        for patient in self.patients:
            if patient.patient_id == patient_id:
                print("Patient ID already exists!")
                return

        name = input("Enter Name: ")
        try:
            age = int(input("Enter Age: "))
            if age <= 0:
                print("Age must be positive!")
                return
        except ValueError:
            print("Please enter a valid age!")
            return
        gender = input("Enter Gender: ")
        phone = input("Enter Phone Number: ")

        patient = Patient(
            patient_id, name, age, gender, phone
        )

        self.patients.append(patient)
        self.save_patients()

        print("Patient added successfully!")
    
    # Save patients in CSV file
    def save_patients(self):

        with open("patients.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Patient ID",
                "Name",
                "Age",
                "Gender",
                "Phone"
            ])

            for patient in self.patients:

                writer.writerow([
                    patient.patient_id,
                    patient.name,
                    patient.age,
                    patient.gender,
                    patient.phone
                ])

        print("Patient records saved successfully!")

    # Load patients from CSV file
    
    def load_patients(self):

        try:
            with open("patients.csv", "r", newline="") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    patient = Patient(
                        row["Patient ID"],
                        row["Name"],
                        int(row["Age"]),
                        row["Gender"],
                        row["Phone"]
                    )

                    self.patients.append(patient)

            print("Patient records loaded successfully!")

        except FileNotFoundError:
            print("CSV file not found!")

        except Exception as e:
            print("Loading error:", e)


    # 2. View All Patients
    def view_patients(self):

        print("\n--- ALL PATIENTS ---")

        if len(self.patients) == 0:
            print("No patient records found.")
            return

        for patient in self.patients:
            patient.display_patient()

    # 3. Search Patient
    def search_patient(self):

        patient_id = input("Enter Patient ID to search: ")

        for patient in self.patients:

            if patient.patient_id == patient_id:
                patient.display_patient()
                return

        print("Patient not found!")

    # 4. Delete Patient
    def delete_patient(self):

        patient_id = input("Enter Patient ID to delete: ")

        for patient in self.patients:

            if patient.patient_id == patient_id:

                self.patients.remove(patient)
                self.save_patients()

                print("Patient deleted successfully!")
                return

        print("Patient not found!")

    # 5. Update Patient Information
    def update_patient(self):

        patient_id = input("Enter Patient ID to update: ")

        for patient in self.patients:

            if patient.patient_id == patient_id:

                print("\n--- UPDATE PATIENT ---")

                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Gender")
                print("4. Update Phone")

                choice = input("Enter your choice: ")

                if choice == "1":
                    patient.name = input("Enter New Name: ")

                elif choice == "2":
                    try:
                        age = int(input("Enter New Age: "))
                        if age <= 0:
                            print("Age must be positive!")
                            return
                        patient.age = age
                    except ValueError:
                        print("Please enter a valid age!")
                        return

                elif choice == "3":
                    patient.gender = input("Enter New Gender: ")

                elif choice == "4":
                    patient.phone = input("Enter New Phone: ")

                else:
                    print("Invalid choice!")
                    return

                print("Patient updated successfully!")
                self.save_patients()
                return

        print("Patient not found!")

    # Add Medical Record
    def add_medical_record(self):

        patient_id = input("Enter Patient ID: ")

        # Check whether patient exists
        patient_found = False

        for patient in self.patients:
            if patient.patient_id == patient_id:
                patient_found = True
                break

        if not patient_found:
            print("Patient not found! Register patient first.")
            return

        disease = input("Enter Disease: ")
        doctor = input("Enter Doctor Name: ")
        diagnosis = input("Enter Diagnosis: ")
        treatment = input("Enter Treatment: ")
        medicine = input("Enter Medicine: ")

        record = MedicalRecord(
            patient_id,
            disease,
            doctor,
            diagnosis,
            treatment,
            medicine
        )

        self.medical_records.append(record)

        self.save_medical_records()

        print("Medical record added successfully!")

    # View Medical Records
    def view_medical_records(self):

        patient_id = input("Enter Patient ID: ")

        found = False

        for record in self.medical_records:

            if record.patient_id == patient_id:

                record.display_record()
                found = True

        if not found:
            print("No medical record found!")

    # Save Medical Records
    def save_medical_records(self):

        with open("medical_records.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Patient ID",
                "Disease",
                "Doctor",
                "Diagnosis",
                "Treatment",
                "Medicine"
            ])

            for record in self.medical_records:

                writer.writerow([
                    record.patient_id,
                    record.disease,
                    record.doctor,
                    record.diagnosis,
                    record.treatment,
                    record.medicine
                ])

        print("Medical records saved successfully!")

    # Load Medical Records
    def load_medical_records(self):

        if not os.path.exists("medical_records.csv"):
            return

        with open("medical_records.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                record = MedicalRecord(
                    row["Patient ID"],
                    row["Disease"],
                    row["Doctor"],
                    row["Diagnosis"],
                    row["Treatment"],
                    row["Medicine"]
                )

                self.medical_records.append(record)

    # Add Medical Record
    def add_medical_record(self):

        patient_id = input("Enter Patient ID: ")

        patient_found = False

        for patient in self.patients:
            if patient.patient_id == patient_id:
                patient_found = True
                break

        if not patient_found:
            print("Patient not found!")
            return

        disease = input("Enter Disease: ")
        doctor = input("Enter Doctor Name: ")
        diagnosis = input("Enter Diagnosis: ")
        treatment = input("Enter Treatment: ")
        medicine = input("Enter Medicine: ")

        record = MedicalRecord(
            patient_id,
            disease,
            doctor,
            diagnosis,
            treatment,
            medicine
        )

        self.medical_records.append(record)

        self.save_medical_records()

        print("Medical record added successfully!")

