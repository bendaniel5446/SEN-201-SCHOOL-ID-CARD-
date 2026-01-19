# Student ID Card Management System (Pure Python)

students = []  # List to store student records

def register_student():
    print("\n--- Register Student ---")
    name = input("Enter Full Name: ")
    matric = input("Enter Matric Number: ")
    dept = input("Enter Department: ")
    level = input("Enter Level: ")
    
    student = {
        "name": name,
        "matric": matric,
        "dept": dept,
        "level": level
    }
    students.append(student)
    print("Student Registered Successfully!\n")

def generate_id_cards():
    print("\n--- Student ID Cards ---")
    if not students:
        print("No students registered yet.\n")
        return
    for s in students:
        print("-------------------------")
        print("STUDENT ID CARD")
        print(f"Name   : {s['name']}")
        print(f"Matric : {s['matric']}")
        print(f"Dept   : {s['dept']}")
        print(f"Level  : {s['level']}")
        print("-------------------------\n")

def verify_student_id():
    print("\n--- Verify Student ID ---")
    matric = input("Enter Matric Number: ")
    found = False
    for s in students:
        if s["matric"] == matric:
            print("ID Verified Successfully!\n")
            found = True
            break
    if not found:
        print("Invalid Student ID!\n")

def main_menu():
    while True:
        print("=== Student ID Card Management ===")
        print("1. Register Student")
        print("2. Generate ID Cards")
        print("3. Verify Student ID")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            register_student()
        elif choice == "2":
            generate_id_cards()
        elif choice == "3":
            verify_student_id()
        elif choice == "4":
            print("Exiting Program...")
            break
        else:
            print("Invalid choice! Try again.\n")

# Run the program
if __name__ == "__main__":
    main_menu()
