def student(name,age,course): 
    print(name) 
    print(age) 
    print(course) 

student("Bharathi",20,"Economoics") 



def student(name,age,course): 
    print(name) 
    print(age) 
    print(course) 

student(name="Bharathi",age=20,course="Economics")  

def student(name,age,course): 
    print(name) 
    print(age) 
    print(course) 

student("Bharathi",age=20,course="Economics") 

def add(*args):   
    total=0 

    for number in args:  
        total=total+number 
    return total 

print(add(10,20,30,40)) 

def largest(*args): 
    maximum=args[0] 

    for number in args: 
        if number > maximum:  
            maximum = number 

    return maximum 

print(largest(10,25,7,40,15))     
