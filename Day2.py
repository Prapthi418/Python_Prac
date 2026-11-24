a = complex(8,2)
b = True 
c = "Pratham" 
d = None 
print(a)
print(b)
print(c)
print(d)
a1 = 9
print(a + a1)
print("The type of a is", type(a))
print("The type of a is", type(b))
print("The type of a is", type(c))
print("The type of a is", type(d))


list1 = [8, 2.3, [-4,5], ["apple","banana"]]
print(list1)

tuple1 = {("parrot","sparrow"),("Lion","Tiger")}
print(tuple1)

dict1 = {"name":"Sakshi","age":20,"canVote":True}
print(dict1)

#Arithmetic operator 
print(5+6)
print(15-6)
print(15*6)
print(15/6)
print(15//6)
print(5%3)
print(2**4)


a=int(input("enter you number:"))
b=int(input("enetry you number:"))
print("Addition of two numbers is ",a+b)
print("Subtraction of two numbers is ",a-b)
print("Multiplication of two numbers is ",a*b)
print("Division of two numbers is ",a/b)
print("floor value of two numbers is ",a//b)
print("Exponential of two numbers is ",a**b)
print("Modulus of two numbers is ",a%b)

#Type casting 
a="1"
b="2"
print(int(a)+int(b))

#Implicit TypeCasting 
c = 1.9 
d = 8
print(c+d)
#Explicit conversion
string = "15"
number = 7 
string_number = int(string) #throws an error if the string is not a valid integer 
sum = number + string_number 
print("The Sun of both the numbers is:", sum)

#Implicit conversion
#Python automatically converts 
#a to int
a = 7
print(type(a))
#Python automatically converts 
#b to float
b = 3.0 
print(type(b))

#Python automatically converts c to float as it is a float addition 
c = a + b
print(c)
print(type(c))

#User input
a = input("Enter your name: ")
print("My name is", a)

x = input("Enter first number: ")
y = input("Enter second number: ")
print(x + y)

print(int(x) + int(y))
