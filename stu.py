class StudentNode:
    def __init__(self, roll_no, name, department, cgpa):
        self.roll_no = roll_no
        self.name = name
        self.department = department
        self.cgpa = cgpa
        self.next = None


class StudentLinkedList:
    def __init__(self):
        self.head = None

    def add_student(self, roll_no, name, department, cgpa):
        new_node = StudentNode(roll_no, name, department, cgpa)
        if self.head is None:
            self.head = new_node
        else:
            # Insert at the end
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print(f"Student with Roll No {roll_no} added successfully.")

    def display_students(self):
        if self.head is None:
            print("No student records to display.")
            return
        current = self.head
        print("\n--- Student Records ---")
        while current:
            print(f"Roll No: {current.roll_no}, Name: {current.name}, "
                  f"Department: {current.department}, CGPA: {current.cgpa}")
            current = current.next

    def search_student(self, roll_no):
        current = self.head
        while current:
            if current.roll_no == roll_no:
                print(f"Student found: Roll No: {current.roll_no}, Name: {current.name}, "
                      f"Department: {current.department}, CGPA: {current.cgpa}")
                return
            current = current.next
        print("Student not found.")

    def delete_student(self, roll_no):
        current = self.head
        prev = None
        while current:
            if current.roll_no == roll_no:
                if prev is None:
                    self.head = current.next
                else:
                    prev.next = current.next
                print(f"Student with Roll No {roll_no} deleted successfully.")
                return
            prev = current
            current = current.next
        print("Student not found.")


# -------- Menu-Driven Interface --------
def main():
    sll = StudentLinkedList()

    while True:
        print("\n--- Student Record Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by Roll Number")
        print("4. Delete Student by Roll Number")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            roll_no = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            cgpa = float(input("Enter CGPA: "))
            sll.add_student(roll_no, name, department, cgpa)
        elif choice == '2':
            sll.display_students()
        elif choice == '3':
            roll_no = int(input("Enter Roll Number to search: "))
            sll.search_student(roll_no)
        elif choice == '4':
            roll_no = int(input("Enter Roll Number to delete: "))
            sll.delete_student(roll_no)
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
