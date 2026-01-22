import sys
import pickle
import os
from datetime import datetime

class Bed:
    def __init__(self):
        self.name = None
        self.age = None
        self.ailment = None
        self.occupied = False
        self.nurse_name = None
        self.prescription_bill = 0.0
        self.admit_time = None
        self.discharge_time = None

class Department:
    def __init__(self, total_beds, nurses_per_bed, total_available_nurses, doctor_name):
        self.total_beds = total_beds
        self.nurses_per_bed = nurses_per_bed
        self.total_available_nurses = total_available_nurses
        self.doctor_name = doctor_name
        self.beds = [Bed() for _ in range(total_beds)]

    def display_chart(self, department_name, hospital_name):
        print(f"\n{hospital_name} - {department_name} Bed Status Chart:")
        for i, bed in enumerate(self.beds):
            print(f"[{'X' if bed.occupied else 'O'}] {bed.name[:3] if bed.occupied else '   '}", end=" ")
            if (i + 1) % 10 == 0:
                print()
        print(f"\nTotal Available Nurses: {self.total_available_nurses}")
        print(f"Department Doctor: {self.doctor_name}\n")

    def view_patient_details(self, department_name):
        try:
            bed_number = int(input(f"\nEnter bed number to view details (1-{self.total_beds}) in {department_name}: "))
            if 1 <= bed_number <= self.total_beds:
                bed = self.beds[bed_number - 1]
                if bed.occupied:
                    print(f"\nPatient Details for Bed {bed_number} in {department_name}:")
                    print(f"Name: {bed.name}")
                    print(f"Age: {bed.age}")
                    print(f"Ailment: {bed.ailment}")
                    print(f"Nurse Assigned: {bed.nurse_name}")
                    print(f"Prescription Bill: ₹{bed.prescription_bill}")
                    print(f"Admitted At: {bed.admit_time}")
                    print(f"Department Doctor: {self.doctor_name}")
                elif bed.discharge_time:
                    print(f"\nBed {bed_number} was last discharged at: {bed.discharge_time}")
                else:
                    print(f"\nBed {bed_number} in {department_name} is vacant.")
            else:
                print("Error: Invalid bed number.")
        except ValueError:
            print("Error: Please enter a valid number.")

    def discharge_patient(self, bed_number, department_name):
        if 1 <= bed_number <= self.total_beds:
            bed = self.beds[bed_number - 1]
            if bed.occupied:
                confirm = input("Are you sure you want to discharge this patient? (y/n): ").lower()
                if confirm == 'y':
                    bed.occupied = False
                    bed.discharge_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    # Calculate duration of stay
                    try:
                        admit_dt = datetime.strptime(bed.admit_time, "%Y-%m-%d %H:%M:%S")
                        discharge_dt = datetime.strptime(bed.discharge_time, "%Y-%m-%d %H:%M:%S")
                        stay_duration = discharge_dt - admit_dt
                    except:
                        stay_duration = "Unknown"

                    print(f"\nPatient: {bed.name}")
                    print(f"Prescription Bill: ₹{bed.prescription_bill}")
                    print(f"Admitted At: {bed.admit_time}")
                    print(f"Discharged At: {bed.discharge_time}")
                    print(f"Duration of Stay: {stay_duration}")
                    
                    # Reset bed
                    bed.name = bed.age = bed.ailment = bed.nurse_name = bed.admit_time = None
                    bed.prescription_bill = 0.0
                    self.total_available_nurses += self.nurses_per_bed
                    print(f"Bed {bed_number} in {department_name} is now vacant.")
            else:
                print(f"Bed {bed_number} in {department_name} is already vacant.")
        else:
            print("Error: Invalid bed number.")

    def occupy_bed(self, bed_number, department_name):
        if 1 <= bed_number <= self.total_beds:
            bed = self.beds[bed_number - 1]
            if not bed.occupied:
                if self.total_available_nurses < self.nurses_per_bed:
                    print(f"Not enough nurses available in {department_name}.")
                    return
                bed.name = input("Enter patient name: ").strip()
                try:
                    bed.age = int(input("Enter patient age: "))
                    if bed.age <= 0:
                        print("Error: Age must be positive.")
                        return
                except ValueError:
                    print("Error: Invalid age entered.")
                    return
                bed.ailment = input("Enter patient ailment: ").strip()
                try:
                    bed.prescription_bill = float(input("Enter prescription bill (₹): "))
                except ValueError:
                    print("Error: Invalid bill amount.")
                    return
                bed.nurse_name = input("Enter assigned nurse name: ").strip()
                bed.admit_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                bed.discharge_time = None
                bed.occupied = True
                self.total_available_nurses -= self.nurses_per_bed
                print(f"Bed {bed_number} in {department_name} is now occupied.")
                print(f"Assigned Nurse: {bed.nurse_name}")
                print(f"Department Doctor: {self.doctor_name}")
            else:
                print(f"Bed {bed_number} in {department_name} is already occupied.")
        else:
            print("Error: Invalid bed number.")

def get_data_filename(hospital_name):
    return f"{hospital_name}_hospital_data.pkl"

def get_credentials_filename():
    return "hospital_credentials.pkl"

def save_data(hospital_name, departments, department_names):
    with open(get_data_filename(hospital_name), "wb") as f:
        pickle.dump((departments, department_names), f)

def load_data(hospital_name):
    filename = get_data_filename(hospital_name)
    if os.path.exists(filename):
        with open(filename, "rb") as f:
            return pickle.load(f)
    return [], []

def load_credentials():
    filename = get_credentials_filename()
    if os.path.exists(filename):
        with open(filename, "rb") as f:
            return pickle.load(f)
    return {}

def save_credentials(credentials):
    with open(get_credentials_filename(), "wb") as f:
        pickle.dump(credentials, f)

def login_or_register():
    credentials = load_credentials()
    while True:
        print("\n1. Login")
        print("2. Register")
        try:
            choice = int(input("Enter choice (1-Login, 2-Register): "))
            if choice == 1:
                username = input("Enter hospital username: ").strip()
                password = input("Enter password: ").strip()
                if username in credentials and credentials[username] == password:
                    print("Login successful.")
                    return username
                else:
                    print("Invalid username or password.")
            elif choice == 2:
                username = input("Choose hospital username: ").strip()
                if username in credentials:
                    print("Username already exists.")
                else:
                    password = input("Choose password: ").strip()
                    credentials[username] = password
                    save_credentials(credentials)
                    print("Registration successful. You can now log in.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Enter a valid number.")

def main():
    hospital_name = login_or_register()
    departments, department_names = load_data(hospital_name)

    if not departments:
        try:
            departments_count = int(input("Enter the number of departments in the hospital: "))
            for i in range(departments_count):
                department_name = input(f"\nEnter the name of department {i + 1}: ").strip()
                total_beds = int(input(f"Enter total beds in {department_name} (max 50): "))
                if total_beds > 50:
                    print("Total beds cannot exceed 50.")
                    return
                nurses_per_bed = int(input(f"Enter nurses per bed in {department_name}: "))
                total_available_nurses = int(input(f"Enter total available nurses in {department_name}: "))
                doctor_name = input(f"Enter the name of the department doctor: ").strip()
                department = Department(total_beds, nurses_per_bed, total_available_nurses, doctor_name)
                department_names.append(department_name)
                departments.append(department)
            save_data(hospital_name, departments, department_names)
        except ValueError:
            print("Error: Please enter valid numbers.")
            return

    while True:
        print("\nMenu:")
        print("1. Display bed status")
        print("2. Occupy a bed")
        print("3. View patient details")
        print("4. Discharge a patient")
        print("5. Exit and restart")
        print("6. Exit completely")

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                for i, dept in enumerate(departments):
                    dept.display_chart(department_names[i], hospital_name)
            elif choice == 2:
                for i, name in enumerate(department_names):
                    print(f"{i + 1}. {name}")
                dept_choice = int(input("Choose department: ")) - 1
                if 0 <= dept_choice < len(departments):
                    bed_number = int(input("Enter bed number to occupy: "))
                    departments[dept_choice].occupy_bed(bed_number, department_names[dept_choice])
                    save_data(hospital_name, departments, department_names)
            elif choice == 3:
                for i, name in enumerate(department_names):
                    print(f"{i + 1}. {name}")
                dept_choice = int(input("Choose department: ")) - 1
                if 0 <= dept_choice < len(departments):
                    departments[dept_choice].view_patient_details(department_names[dept_choice])
            elif choice == 4:
                for i, name in enumerate(department_names):
                    print(f"{i + 1}. {name}")
                dept_choice = int(input("Choose department: ")) - 1
                if 0 <= dept_choice < len(departments):
                    bed_number = int(input("Enter bed number to discharge: "))
                    departments[dept_choice].discharge_patient(bed_number, department_names[dept_choice])
                    save_data(hospital_name, departments, department_names)
            elif choice == 5:
                print("Restarting system...\n")
                return main()
            elif choice == 6:
                print("Exiting. Data saved successfully.")
                save_data(hospital_name, departments, department_names)
                sys.exit()
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
