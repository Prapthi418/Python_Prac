"""name = "Harry" 
friend = "Rohan" 
anotherfriend = 'Lovish' 
apple = '''He said,
Hi Harry 
hey I am good 
"I want to eat an apple"'''

print("Hello,"+name)
#print(apple)
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
#print(name[5]) # Throws an error
print("Lets use a for loop\n")
for character in name: 
    print(character)

for character in apple: 
    print(character)    
"""
 #String Slicing 
names = "Harry,Shubham"
print(names[0:5])   
print(len(names))

fruit = "Mango"
len1 = len(fruit)
print("Mango is a", len1,"letter word.")
mangoLen = len(fruit)
print(mangoLen)
print(fruit[0:4]) #including 1 but not 4 
print(fruit[1:4])
print(fruit[:5])
print(fruit[0:-3])
print(fruit[:len(fruit)-3])
print(fruit[-1:len(fruit)-3])
print(fruit[-3:-1])

nm="Harry"
print(nm[-4:-2])
