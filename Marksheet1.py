import psycopg2 

print("Starting connection")
try:
    connection = psycopg2.connect(dbname = "userDB",
host = "localhost", user = "postgres", password = "123456", port = "5432")
    cur = connection.cursor() 
    print("connection Succ")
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

def char_validation(message):
    while True:
        value = input(message)
        if len(value)>150:
            print("Name too long, only 150 allowed")
            continue

        if not value.replace(" ", "").isalpha():
            print("Only characters allowed")
            continue

        return value

Name = char_validation('enter your name : ')
Roll_num = number_validation('enter your Roll Number : ')
Father_Name = char_validation("enter Father's name: ")
Mother_Name = char_validation("enter Mother's name: ")
School_Name = char_validation('enter School Name : ')
Science  =number_validation ('enter science marks: ')
Maths  =number_validation ('enter maths marks: ' )
English  =number_validation('enter english marks: ' )
Social  =number_validation('enter social marks: ' )
Hindi =number_validation('enter hindi marks: ')
 
total = Science + Maths+ English + Social+Hindi
percentage = total/5

if(Science< 33 or English < 33 or Maths < 33 or Social<33 or Hindi < 33):
    Result = 'Fail'
else :
    Result = 'Pass'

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

science_grade = get_grade(Science)
math_grade = get_grade(Maths)
english_grade = get_grade(English)
social_grade = get_grade(Social)
hindi_grade = get_grade(Hindi)

def get_distinction(marks):
    if marks > 75:
        return 'Yes'
    else:
        return 'No'

science_dist =get_distinction (Science)
math_dist = get_distinction(Maths)
english_dist = get_distinction(English)
social_dist = get_distinction(Social)
hindi_dist = get_distinction(Hindi)

mother_school_combined_len = len(f"Mother's Name : {Mother_Name}") + len(f"School Name : {School_Name}")
details = [
    f"Name : {Name}",
    f"Roll Number : {Roll_num}",
    f"Mother's Name : {Mother_Name} |     School Name : {School_Name}",
    f"Father's Name : {Father_Name}",
    f"School Name : {School_Name}",
    f"Total: {total} | Per: {percentage}% | Result: {Result}"
]
max_detail_len = max(max(len(d) for d in details), mother_school_combined_len)


w_sub, w_mark, w_grade, w_distinction = 50,40,40, 10
table_width = w_sub + w_mark + w_grade + w_distinction
max_len = 120
inner_width = max(table_width, max_len)
width = inner_width + 4
text_width = width-2

print("\n")
print ("-" * width)
print("|"+ "Marksheet".center(width-1) + "|")
print ("-" * width)
name_str = f"Name : {Name}"
if len(name_str) > max_len:
    print("|" + name_str[:max_len].ljust(text_width) + " |")
    print("|" + (" " * 7 + name_str[max_len:]).ljust(text_width) + " |")
else:
    print("|" + name_str.ljust(text_width) + " |")

print("|" + f"Roll Number : {Roll_num}".ljust(width-2) +" |")
mother_str = f"Mother's Name: {Mother_Name}"

if len(mother_str) > max_len:
    print("|" + mother_str[:max_len].ljust(text_width) + " |")
    print("|" + (" " * 15 + mother_str[max_len:]).ljust(text_width) + " |")
else:
    print("|" + mother_str.ljust(text_width) + " |")

school_str = f"School Name: {School_Name}"

if len(school_str) > max_len:
    print("|" + school_str[:max_len].ljust(text_width) + " |")
    print("|" + (" " * 13 + school_str[max_len:]).ljust(text_width) + " |")
else:
    print("|" + school_str.ljust(text_width) + " |")

father_str = f"Father's Name : {Father_Name}"
if len(father_str) > max_len:
    print("|" + father_str[:max_len].ljust(text_width) + " |")
    print("|" + (" " *16 + father_str[max_len:]).ljust(text_width) + " |")

else:
    print("|" + father_str.ljust(text_width) + " |")

print ("-" * width)
print("|" + (f"{'Subject' :<30}{'|' : <20}{'Marks' : <20}{'|' : <20}{'Grade': <20}{'|' : <10}{'Distinction': <10}").ljust(width-2)+ " |")
print ("-" * width)
print("|" + (f"{'Science': <30}{'|' : <20}{Science : <2}{'/100' :<18}{'|' : <20}{science_grade: <20}{'|' : <15}{science_dist: <15}").ljust(width-2) +" |")
print ("-" * width)
print("|" + (f"{'Maths': <30}{'|' : <20}{Maths : <2}{'/100' :<18}{'|' : <20}{math_grade: <20}{'|' : <15}{math_dist: <15}").ljust(width-2) + " |")
print ("-" * width)
print("|" + (f"{'Social': <30}{'|' : <20}{Social : <2}{'/100' :<18}{'|' : <20}{social_grade: <20}{'|' : <15}{social_dist: <15}").ljust(width-2) +" |")
print ("-" * width)
print("|" + (f"{'English': <30}{'|' : <20}{English : <2}{'/100' :<18}{'|' : <20}{english_grade: <20}{'|' : <15}{english_dist: <15}").ljust(width-2) + " |")
print ("-" * width)
print("|" + (f"{'Hindi': <30}{'|' : <20}{Hindi : <2}{'/100' :<18}{'|' : <20}{hindi_grade: <20}{'|' : <15}{hindi_dist: <15}").ljust(width-2)+ " |")
print ("-" * width)
print("|" +(f"{'total: ':<2}{total: <9}{'percentage: ':<2}{percentage : <9}{'Result: ': <2}{Result : <9}").ljust(width-2)+ " |")
print ("-" * width)


insert_query =""" INSERT INTO student(roll_number,name,mother_name,father_name,school_name,science_marks,maths_marks,english_marks,hindi_marks,social_marks)VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
values = (Roll_num,Name,Mother_Name,Father_Name,School_Name,Science,Maths,English,Hindi,Social)
cur.execute(insert_query, values)
connection.commit()
print("DB Entry Done")
cur.close()
connection.close()
