#

# python is a programming language that lets you work quickly and integrate systems more effectively. It is known for its simplicity and readability, making it a popular choice for beginners and experienced developers alike. Python supports multiple programming paradigms, including procedural, object-oriented, and functional programming. It has a large standard library and a vibrant ecosystem of third-party packages, which makes it suitable for a wide range of applications, from web development to data analysis and machine learning.

# How to define a value in Python:
# In Python, you can define a value by assigning it to a variable using the equals sign (=). For example, you can define a variable called "x" and assign it the value of 10 like this:
name = "John"
age = 30
time = '21:24'

# if we to print the values of the variables, we can use the print() function. For example:
print(name)  # Output: John 
# if we want to use f-strings to format the output, we can do it like this:
print(f"My name is {name} and I am {age} years old.")  

# list in python is a collection of items that can be of different data types. Lists are defined using square brackets [] and can be modified after creation. For example, you can create a list of numbers like this:
numbers = [1, 2, 3, 4, 5]
# if want to print the values inside the list, we can use for loop to iterate through the list and print each value. For example:
for number in numbers:
    print(number)  # Output: 1 2 3 4 5


# There are something called "dictionaries" in python, which are collections of key-value pairs. Dictionaries are defined using curly braces {} and can be modified after creation. For example, you can create a dictionary of a person's information like this:
# The diferent between list and dictionary is that list is ordered and indexed by position, while dictionary is unordered and indexed by keys. For example, you can create a dictionary of a person's information like this:

schedule = {
    "Monday": "Math",
    "Tuesday": "Science",
    "Wednesday": "History",
    "Thursday": "Art",
    "Friday": "Physical Education"
}

print(schedule["Monday"]) # Output: Math
for key, value in schedule.items(): # allows you can use items() method to iterate through the dictionary and print each key-value pair. For example:
    print(f"{key} : {value}")  # Output: Monday : Math, Tuesday : Science, Wednesday : History, Thursday : Art, Friday : Physical Education

# if statement
# else statement

hour = 20
if hour <= 20: # if keyword is used to check if a condition is true or false. If the condition is true, the code block inside the if statement will be executed. If the condition is false, the code block inside the else statement will be executed. For example:
   print("the time for work has come")
else: # else keyword is used to specify a block of code that will be executed if the condition in the if statement is false. For example:
    print("the time for work has not come yet")


# if stetement
# else statement
# elif statement

hours = int(input("ادخل الوقت الحالي: "))
if hours >= 21:
    print("وقت النوم")
elif hours >= 20 and hours <21:
    print("داخل الجلسة")
elif (hours >= 19):
    print("استعد الجلسة بعد ساعة")
elif hours >= 17:
    print('وقت صلاة المغرب ')
elif hours >= 15:
    print("وقت صلاة العصر و الرياضة")
else:
    print("لم يحن الوقت بعد")