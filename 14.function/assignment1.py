# Q1
# def greet():
#     print("Hello, Python!")

# greet()


# # Q2
# def show_name():
#     print("JIYA")

# show_name()
# show_name()
# show_name()


# # Q3
# def print_line():
#     print("--------------------")

# print_line()
# print("Python Functions")
# print_line()


# # Q4
# def show_rules():
#     print("1. Be punctual.")
#     print("2. Respect everyone.")
#     print("3. Keep the classroom clean.")

# show_rules()


# # Q5
# def show_square():
#     print("****")
#     print("****")
#     print("****")
#     print("****")

# show_square()


# # Q6
# def show_menu():
#     print("1. Start")
#     print("2. Settings")
#     print("3. Exit")

# show_menu()
# show_menu()


# # Q7
# def morning_message():
#     print("Good morning!")

# def evening_message():
#     print("Good evening!")

# evening_message()
# morning_message()


# # Q8
# def show_student_card():
#     print("Student Card")
#     print("Name: Shrushti")
#     print("Roll Number: 101")

# show_student_card()


# # Q9
# def print_numbers():
#     print(1)
#     print(2)
#     print(3)
#     print(4)
#     print(5)

# print_numbers()
# print_numbers()


# # Q10
# def show_pattern():
#     print("*")
#     print("**")
#     print("***")
#     print()

# show_pattern()
# show_pattern()


# # Q11
# def show_header():
#     print("STUDENT REPORT")
#     print("--------------------")

# def show_body():
#     print("Name: Shrushti")
#     print("Subject: Python")
#     print("Marks: 90")

# def show_footer():
#     print("--------------------")
#     print("End of Report")

# show_header()
# show_body()
# show_footer()


# # Q12
# def show_separator():
#     print("====================")

# print("Student Details")
# show_separator()
# print("Name: Shrushti")
# print("Roll Number: 101")
# show_separator()
# print("End of Report")


# # Q13
# def step_one():
#     print("Step One")

# def step_two():
#     print("Step Two")

# def step_three():
#     print("Step Three")

# step_three()
# step_one()
# step_two()


# # Q14
# def show_table_heading():
#     print("Name       Roll No.")
#     print("-------------------")

# show_table_heading()
# print("Shrushti   101")
# print("Priya      102")


# # Q15
# def print_stars():
#     print("*****")

# print_stars()
# print_stars()
# print_stars()
# print_stars()


# # Q16
# def show_welcome():
#     print("Welcome to our program!")
#     print("Course: Python Programming")

# show_welcome()
# print("Let's start learning.")


# # Q17
# def show_help():
#     print("Calculator Instructions:")
#     print("1. Choose an operation.")
#     print("2. Enter the numbers.")
#     print("3. View the result.")

# show_help()
# print("Calculator Menu")
# print("1. Addition")
# print("2. Subtraction")
# print("3. Multiplication")
# print("4. Division")


# # Q18
# def opening_line():
#     print("====================")
#     print("       RECEIPT")
#     print("====================")

# def closing_line():
#     print("====================")
#     print("Thank you for shopping!")

# opening_line()
# print("Item: Notebook")
# print("Price: Rs. 50")
# print("Total: Rs. 50")
# closing_line()


# # Q19
# def print_box():
#     print("+----------+")
#     print("| Hello!   |")
#     print("+----------+")

# print_box()
# print_box()


# # Q20
# def show_title():
#     print("PYTHON PROGRAM")
#     print("====================")

# def show_menu():
#     print("1. Start")
#     print("2. Help")
#     print("3. Exit")

# def show_closing():
#     print("Thank you for using the program!")

# show_title()
# show_menu()
# show_closing()

#q 21
# def greet():
#   print("Hello")
# greet()

#q22
# def welcome():
#     print("Welcome")
# welcome()

#q23


# def show():
#     print("Hello")
# show()

#q24
# def print_report():
#     print("Report")

# print_report()

# q25
# def a():
#     print("A")

# def b():
#     print("B")

# a()
# b()
# a()

#q26
# def message():
#     print("Python")

# message()
# message()
# message()
# message()  # 4 times

#q27
# def example():
#     print("One")
#     print("Two")

# print("Three")


# def info(a,b,c,*args):
#     print(a,b)
   

# info(9,8,7,4,3,2,1,a="6",b="5")

# def divide(c,d,/,*,a,b,name="jiya"):
#     return a/b, c+d,name

# print(divide(14,15,a=15,b=3,))


# def divide(c,d="jiya",/,*,a,b):
#     return a/b, c,d

# print(divide(14,a=15,b=3,))

# def create_user(name, /, age, city):
#     return f"{name}, age {age}, from {city}"

# print(create_user("Asha", age=20, city="Pune"))

# def book_ticket(source, destination, /, *, passenger, seat="regular"):
#     print(source, "to", destination)
#     print("Passenger:", passenger)
#     print("Seat:", seat)

# book_ticket("Pune", "Mumbai", passenger="Asha", seat="window")
# book_ticket("Pune", "Mumbai", passenger="Asha")


# def add(d,k,l,*args,**kwargs):
#     print(kwargs,args)
#     print(d,k,l)
#     print(type(kwargs))
#     print(type(args))
# add(d=10,k=20,l=30,a=20,b=50,c=70)


# def info(a,b,c,*args):
#     print(a,b,c,args)
   

# info(9,8,7,4,3,2,1,a="6",b="5")

# def calculate_factorial(n):
   
#     if n<0 :
#         return 
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
# print(calculate_factorial(0)) 


# str = "python"
# a = len(str)-1
# for char in str:
#     if char==str:
#         print(a)



# def add(a, b, c):
#     return a + b + c

# numbers = 10, 20, 30
# print(add(numbers))  

# def square(number):
#     """Return the square of a number."""
#     return number * number

# print(square(5))       
# print(square.__doc__)  

# total = 100
# total = 90
# def calculate():
   
#     print(total)
#     # total = 10

# calculate()
# print(total)

x = 10

# def demo():
#     global x
#     print(x)
#     x = 20

# demo()
# print(x)

# if True:
#     score = 50
# print(score)


# def aryan(a,b):
#     return a-b
# print(aryan(b=10,a=3))



result = ""
count = 1
word = input("Enter a word: ").strip()
length = len(word)
for i in range(1,length):
  if word[i] == word[i-1]:
    count += 1
  else:
    result += word[i-1] + str(count)
    count = 1

result += word[length-1] + str(count)
print(result)

