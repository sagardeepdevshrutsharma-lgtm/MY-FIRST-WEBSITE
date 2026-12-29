question = input("Whatsup?")
name = input("what is your name? ")

if question == "hello":
  print ("hi!")
  
print ("hello", name) 

print ("how old are you?")
age = input()
print ("you are ", age ,"yaers old")

print("Do you want me to introduce myself? (either say yes/who are you ?/what are you ?) ")

answer = input() 
response = ("i am a rule based machine code.")

if answer == ("yes"):
  print (response)

elif answer == ("who are you ?"):
  print (response)

elif answer == ("what are you ?"):
  print (response)

else:
    print ("ohk...") 

while True:

   print("what do want me to solve?")
   question = input()

   if question == ("exit"):
    print ("goodbye!")
    break

   elif question == ("a raised to the power of b"):
    a = int(input()) 
    b = int(input())
    print (a**b)

   elif question == ("remainder of a divided by b"):
    a = int(input())
    b = int(input())
    print (a%b) 

   elif question == (" dividend of a divided by b"):
    a = int(input())
    b = int(input())
    print (a//b)

   elif question == ("a + b"):
    a = int(input("Enter your number"))
    b = int(input("Enter your number"))
    print(a + b)

   elif question == ("a x b"):
    a = int(input("Enter your number"))
    b = int(input("Enter your number"))
    print(a * b)

   if question == ("a / b"):
    a = int(input("Enter your number"))
    b = int(input("Enter your number"))
    
    elif b == 0:
        print ("cannot be divided by zero")
    else:
        print(a / b)
     
   elif question == ("a - b"):
    a = int(input("Enter your number"))
    b = int(input("Enter your number"))
    print(a - b)

    

