import psycopg2

print("Starting connection")

try:
    connection = psycopg2.connect(
        dbname="userDB",
        host="localhost",
        user="postgres",
        password="123456",
        port="5432"
    )

    cur = connection.cursor()
    print("Connection Success")

except:
    raise

def number_validation(message):
    while True:
        value = input(message)

        if not value.isdigit():
            print("Only numbers allowed")
            continue

        num = int(value)

        if num > 100:
            print("Enter Number below 100")
            continue

        return num
        
def rnumber_validation(message):
    while True:
        value = input(message)
        
        if not value.isdigit():
            print("Only numbers allowed")
            continue
        
        num = int(value)

        if num > 100:
            print("Enter Number below 100")
            continue
        get_rollnum = '''SELECT roll_number from student where roll_number = %s '''
        cur.execute(get_rollnum, (value,))
    
        roll = cur.fetchone()
        if roll is not None:
            print("Roll Number Already Exists")
            continue
        
        return num


def char_validation(message):
    while True:
        value = input(message)

        if len(value) > 100:
            print("Name too long, only 150 allowed")
            continue

        if not value.replace(" ", "").isalpha():
            print("Only characters allowed")
            continue

        return value


def get_grade(marks):

    if marks > 90:
        return 'A'

    elif marks >= 75:
        return 'B'

    elif marks >= 65:
        return 'C'

    elif marks >= 45:
        return 'D'

    elif marks >= 35:
        return 'E'

    else:
        return 'F'


def get_result(science, maths, english, social, hindi):

    if (
        science < 33 or
        maths < 33 or
        english < 33 or
        social < 33 or
        hindi < 33
    ):
        return "Fail"

    return "Pass"

def get_distinction(marks):
    if marks > 75:
        return 'Yes'
    else:
        return 'No'


def print_marksheet(student):

    roll_number = student[1]
    name = student[2]
    mother_name = student[3]
    father_name = student[4]
    school_name = student[5]

    science = student[6]
    maths = student[7]
    english = student[8]
    hindi = student[9]
    social = student[10]

    total = science + maths + english + hindi + social
    percentage = total / 5

    result = get_result(
        science,
        maths,
        english,
        social,
        hindi
    )


    max_len = 120
    width = 140
    text_width = width-2

    print("\n")
    print ("-" * width)
    print("|"+ "Marksheet".center(width-1) + "|")
    print ("-" * width)
    name_str = f"Name : {name}"
    if len(name_str) > max_len:
        print("|" + name_str[:max_len].ljust(text_width) + " |")
        print("|" + (" " * 7 + name_str[max_len:]).ljust(text_width) + " |")
    else:
        print("|" + name_str.ljust(text_width) + " |")

    print("|" + f"Roll Number : {roll_number}".ljust(width-2) +" |")
    mother_str = f"Mother's Name: {mother_name}"

    if len(mother_str) > max_len:
        print("|" + mother_str[:max_len].ljust(text_width) + " |")
        print("|" + (" " * 15 + mother_str[max_len:]).ljust(text_width) + " |")
    else:
        print("|" + mother_str.ljust(text_width) + " |")

    school_str = f"School Name: {school_name}"

    if len(school_str) > max_len:
        print("|" + school_str[:max_len].ljust(text_width) + " |")
        print("|" + (" " * 13 + school_str[max_len:]).ljust(text_width) + " |")
    else:
        print("|" + school_str.ljust(text_width) + " |")

    father_str = f"Father's Name : {father_name}"
    if len(father_str) > max_len:
        print("|" + father_str[:max_len].ljust(text_width) + " |")
        print("|" + (" " *16 + father_str[max_len:]).ljust(text_width) + " |")

    else:
        print("|" + father_str.ljust(text_width) + " |")
    print("-" * width)

    print("|" + (f"{'Subject' :<30}{'|' : <20}{'Marks' : <20}{'|' : <20}{'Grade': <20}{'|' : <10}{'Distinction': <10}").ljust(width - 2)+ " |")
    print("-" * width)

    subjects = [
        ("Science", science),
        ("Maths", maths),
        ("English", english),
        ("Hindi", hindi),
        ("Social", social)
    ]

    for sub, marks in subjects:
        print("|" + (f"{sub: <30}{'|' : <20}{marks : <2}{'/100' :<18}{'|' : <20}{get_grade(marks): <20}{'|' : <15}{get_distinction(marks): <13}").ljust(width-2) +" |")
        print("-" * width)

    print("|" +(f"{'Total: ':<2}{total: <9}{'Percentage: ':<2}{percentage : <9}{'Result: ': <2}{result : <9}").ljust(width-2)+ " |")

    print("-" * width)


def add_student():

    print("\nADD STUDENT\n")

    name = char_validation("Enter Name : ")

    roll_num = rnumber_validation("Enter Roll Number : ")
    
    
        
    father_name = char_validation("Enter Father's Name : ")

    mother_name = char_validation("Enter Mother's Name : ")

    school_name = char_validation("Enter School Name : ")

    science = number_validation("Enter Science Marks : ")

    maths = number_validation("Enter Maths Marks : ")

    english = number_validation("Enter English Marks : ")

    social = number_validation("Enter Social Marks : ")

    hindi = number_validation("Enter Hindi Marks : ")

    insert_query = """
    INSERT INTO student
    (
        roll_number,
        name,
        mother_name,
        father_name,
        school_name,
        science_marks,
        maths_marks,
        english_marks,
        hindi_marks,
        social_marks
    )
    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        roll_num,
        name,
        mother_name,
        father_name,
        school_name,
        science,
        maths,
        english,
        hindi,
        social
    )

    cur.execute(insert_query, values)

    connection.commit()

    print("Student Added Successfully")

def update_student_marks():

    print("\nUPDATE STUDENT MARKS\n")

    roll_number = number_validation("Enter Roll Number : ")

    fetch_query = """
    SELECT *
    FROM student
    WHERE roll_number = %s
    """

    cur.execute(fetch_query, (roll_number,))

    student = cur.fetchone()

    if not student:
        print("Student Not Found")
        return

    print("\nExisting Marks")

    print(f"1. Science : {student[6]}")
    print(f"2. Maths   : {student[7]}")
    print(f"3. English : {student[8]}")
    print(f"4. Hindi   : {student[9]}")
    print(f"5. Social  : {student[10]}")

    choice = input(
        "\nWhich subject marks do you want to update? : "
    ).lower()

    new_marks = number_validation("Enter New Marks : ")

    if choice == "science":

        query = """
        UPDATE student
        SET science_marks = %s
        WHERE roll_number = %s
        """

    elif choice == "maths":

        query = """
        UPDATE student
        SET maths_marks = %s
        WHERE roll_number = %s
        """

    elif choice == "english":

        query = """
        UPDATE student
        SET english_marks = %s
        WHERE roll_number = %s
        """

    elif choice == "hindi":

        query = """
        UPDATE student
        SET hindi_marks = %s
        WHERE roll_number = %s
        """

    elif choice == "social":

        query = """
        UPDATE student
        SET social_marks = %s
        WHERE roll_number = %s
        """

    else:
        print("Invalid Subject")
        return
    print("\nExisting Marks")

    print(f"1. Science : {student[6]}")
    print(f"2. Maths   : {student[7]}")
    print(f"3. English : {student[8]}")
    print(f"4. Hindi   : {student[9]}")
    print(f"5. Social  : {student[10]}")
    cur.execute(query, (new_marks, roll_number))

    connection.commit()

    print("Marks Updated Successfully")

def view_marksheet():

    print("\nVIEW MARKSHEET\n")

    roll_number = number_validation("Enter Roll Number : ")

    query = """
    SELECT *
    FROM student
    WHERE roll_number = %s
    """

    cur.execute(query, (roll_number,))

    student = cur.fetchone()

    if not student:
        print("Student Not Found")
        return

    print_marksheet(student)

while True:

    print("\n")
    print("1. Add Student")
    print("2. Update Student Marks")
    print("3. View Marksheet")
    print("4. Exit")

    choice = input("\nEnter Your Choice : ")

    if choice == "1":

        add_student()

    elif choice == "2":

        update_student_marks()

    elif choice == "3":

        view_marksheet()

    elif choice == "4":

        print("Exiting Program")

        break

    else:

        print("Invalid Choice")


cur.close()
connection.close()
