from abc import ABC, abstractmethod
# Parent Class
class Person(ABC):

    def __init__(self, name, age, gender):
        self.__name = name
        self.__age = age
        self.__gender = gender
    @abstractmethod
    def show_details(self):
        pass

    # Getter for name
    @property
    def name(self):
        return self.__name

    # Setter for name
    @name.setter
    def name(self, value):
        self.__name = value

    # Getter for age
    @property
    def age(self):
        return self.__age

    # Setter for age
    @age.setter
    def age(self, value):
        if value > 0:
            self.__age = value
        else:
            raise ValueError("Age must be positive")

    # Getter for gender
    @property
    def gender(self):
        return self.__gender

    @gender.setter
    def gender(self, value):
        self.__gender = value


# Child Class
class Patient(Person):

    def __init__(self, patient_id, name, age, gender, phone):

        super().__init__(name, age, gender)

        self.__patient_id = patient_id
        self.__phone = phone

    @property
    def patient_id(self):
        return self.__patient_id

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.__phone = value

    def display_patient(self):

        print("\n--- PATIENT DETAILS ---")
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Phone:", self.phone)
    def show_details(self):
        self.display_patient()


# Medical Record Class
class MedicalRecord:

    def __init__(self, patient_id, disease, doctor, diagnosis, treatment, medicine):

        self.patient_id = patient_id
        self.disease = disease
        self.doctor = doctor
        self.diagnosis = diagnosis
        self.treatment = treatment
        self.medicine = medicine

    # Display Medical Record
    def display_record(self):

        print("\n--- MEDICAL RECORD ---")
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)
        print("Doctor:", self.doctor)
        print("Diagnosis:", self.diagnosis)
        print("Treatment:", self.treatment)
        print("Medicine:", self.medicine)

