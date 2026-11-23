#kwargs
"""def student(**kwargs): 
    print(kwargs)

student(name="Pratham",age=18,course="Python")

def student(**kwargs):
    print(kwargs["name"])
    print(kwargs["age"])
    print(kwargs["course"])

student(name="Pratham", age=18, course="Python")


def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
        
student(name="Pratham", age=18, course="Python")

def my_profile(**kwargs):
    print(kwargs)
my_profile(name="Pratham")

my_profile(name="Pratham",age=18)

my_profile(name="Pratham",age=18,language="Python",city="mumbai")


def my_profile(**kwargs):
    for key,value in kwargs.items():
        print(key, ":", value)

my_profile(name="Pratham",age=18,language="Python",city="mumbai")

#combining args and kwargs

def student(*args,**kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

student("Pratham",18,"Python", city="Mumbai", country="India")


def student(*args,**kwargs):

    print("Student details:")

    for value in args:
        print(value)

    for key,value in kwargs.items(): 
        print(key,":", value)

student("Pratham",18,"Python", city="Mumbai", country="India")            
 

def employee(*args,**kwargs):
    print("Employee details:")

    for value in args:
        print(value)

    for key,value in kwargs.items():
        print(key, ":", value)

employee("Pratham",22,"IT",city="Mumbai",Salary=25000,company="abc")
     

"""
def student(name,age,course):
    print("Name:",name)
    print("Age:",age)
    print("Course:",course)

details = ["Pratham",18,"Python"]

student(*details)

#Unpacking a tuple using *

def add(a,b,c):
    print("Total:",a+b+c)

numbers = (10,20,30)    

add(*numbers)


#Unpacking a dictionary using **
def student(name,age,course):
    print("Nmae:",name)
    print("Age:",age)
    print("Course:",course)

detials = {
    "name":"Pratham",
    "age":18,
    "course":"Python"
}    

student(**detials)

def employee(name,age,department):
    print("Name:",name)
    print("Age:",age)
    print("Department:",department)

details = {
    "name":"Pratham",
    "age":18,
    "department":"IT"
}    

employee(**details)