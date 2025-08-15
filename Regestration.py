import csv
import random

def add():
    def generate_reg_num():
        l=""
        for i in range (4):
            reg_num=f"{random.randint(0,9)}"
            l=l+reg_num
        print(f"Regestration No. is {l}")
        return l
    
    def append_to_csv(file_name, data):
        with open(file_name, 'a', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(data)
    
    def main(file_name):
        
        headers = ['Student Name', 'Regestration No.' ,'Date of Birth', "Father's Name", 'Contact', 'Address']
        
        # Checking if the file exists and adding headers if not
        try:
            with open(file_name, 'r') as csvfile:
                pass
        except FileNotFoundError:
            with open(file_name, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(headers)
        
        # Taking input for student details
        student_name = input("Enter student's name: ")
        dob = input("Enter student's date of birth (YYYY-MM-DD): ")
        father_name = input("Enter father's name: ")
        contact = input("Enter contact number: ")
        address = input("Enter address: ")
        
        # Appending the data to CSV file
        data = [student_name,generate_reg_num(), dob, father_name, contact, address]
        append_to_csv(file_name, data)
        print("Student details added successfully.")
    return main(file_name)

def find(file_name):
    def find_input_in_csv(file_name, target_field, target_input):
        found = False
        with open(file_name, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if target_input == row[target_field]:
                    found = True
                    print(f"""\n                            Name: {row['Student Name']}
                            Regestration No. : {row['Regestration No.']}
                            Date of Birth: {row['Date of Birth']}
                            Father's Name: {row["Father's Name"]}
                            Contact: {row['Contact']}
                            Address: {row['Address']}\n""")
        if not found:
            print(f"{target_field.capitalize()} '{target_input}' not found in CSV file.")
    # Example usage:
    
    target_field = input("""Enter the field you want to search
                            1 for Student Name
                            2 for Regestration No.
                            3 for Date of Birth
                            4 for Father's Name
                            5 for Contact
                            6 for Address:""")
    
    if target_field == "1":
        target_field="Student Name"
    
    elif target_field == "2":
        target_field="Regestration No."
    
    elif target_field == "3":
        target_field="Date of Birth"
    
    elif target_field == "4":
        target_field="Father's Name"
    
    elif target_field == "5":
        target_field="Contact"
    
    elif target_field == "6":
        target_field="Address"
    
    target_input = input(f"Enter the {target_field} you want to find: ")
    find_input_in_csv(file_name, target_field, target_input)


if __name__ == "__main__":
    file_name= "students_record.csv"
    while True:
        cmd=int(input("""\nEnter
                    0 to exit
                    1 to add data
                    2 to find data
                    3 to create/switch to another file:"""))
        if cmd== 0:
            break
        elif cmd== 1:
            add()
        elif cmd== 2:
            find(file_name)
        elif cmd== 3:
            filename= input("\nEnter the file name:")
            file_name=filename+".csv"

