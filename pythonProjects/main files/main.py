#First actual pthon project
import math

#Creating a variable
#variable_name = value
first_name = 'Hendrix '    #String
last_name = 'T.'           #String
full_name = first_name + ' ' + last_name
age = 15;                  #Integer
height = 1.76               #Float/ decimal
are_you_human = True       #Boolean

print(type(full_name)) #returns 'str' meaning string
print(type(age)) #returns 'int' meaning integer
print(type(height))#returns 'float' meaning float/decimal
print(type(are_you_human))#returns 'bool' meaning boolean

#To add all these variables together, we'll need to use the string cast

print('My name is ' + full_name +
      ' and My age is ' + str(age) +
      ' and My height is ' + str(height) + 'cm ' +
      'and I am a human, ' + str(are_you_human))

#We could also use multiple assignment to assign the variables
full_name, age, height = 'nigga', 15, 1.69
print('PYTHON doesn"t care about to variables with same names ' + str(height))

#Here are some usefull python methods and what the do
print(len(full_name))  #len(var) returns the number of characters in the variable
print(full_name.find('e')) #var_name.find(value) returns the amount of an value in a variable
print(full_name.capitalize()) #capitalizes the first letter in a strin
print(full_name.upper()) #turns all letters into uppercase
print(full_name.lower()) #turns all letters into lowercase
print(full_name.isdigit()) #returns true or false if our car is a string or not
print(full_name.isalpha()) #checks if the var contains only alphabet letters
print(full_name.count('e')) #counts the amount of a specific value in a var
print(full_name.replace('e', 'i')) #replaces a value with another
print(full_name * 3)
#You notice that we changed the full_name value to 'nigga' and every other code below it obeys that

pi = 3.14

print(round(pi))  #round(value) rounds a float to the nearest whole umber
print(math.ceil(pi))  #math.ceil(value) rounds a float up
print(math.floor(pi)) #math.floor(value) rounds a float down
print(abs(-pi)) #abs(value) converts the value so that it must be positve
print(pow(pi, 2)) #pow(number, exponent) raises a number to a specified exponenet
print(math.sqrt(pi)) #math.sqrt(value) finds the square root of a number
print(max(pi, height)) #returns the highest value between the given values
print(min(pi, height)) #returns the lowest calue between the given values

#Next Up Slicing
#we can splice by indexing[] or using slice()
#slice(start,stop,step),[start:stop:step] step is an optional feild and is 1 by default
name = 'Hendrix T.'
first_name = name[:7] #this is aslo thesame as name[0:7:1]
last_name = name[7:] #this is thesame as name[7:10:1]
full_name = name[:] #this is thesame as name[::] or name[0:10:1]
step_3 = name[::2] #print every odd numbered character from the first
reversed_name = name[::-1]#starts counting the indexes from the last
#every character has a negative index which is counted from the end and when indexing in python the first index(0) is excluded
url ="http://prazio'sbane.com"
domain_name = url[slice(0, -4)] #using the negative index ensures that the method counts backwards
print(first_name)
print(last_name)
print(full_name)
print(step_3, reversed_name, domain_name)

#in python, we use = for assignment and == for comparison unlike === in javascript
#Two things that matter in python are precedention and indentation
#Declaring inouts and if statements

beer = input('Do ya want a beer?')

#if condtion:
#    //code Block
if beer == 'yes' or beer == 'sure':
    height = input('How tall are you in ft.?')
    if float(height) >= 5.5:
         print("Okay i'll get you one")
    elif float(height) == 6:  #elif satnds for else if preceeds
         print("Okay i'll get you one")
         # this code never runs because the if statement that it preceeds already meets the condition
    elif float(height) >= 4.5:
         print('Can I see your ID?')
    else :
         print("I'm sorry but you look to small to get a beer")
else:
    print('Okay')

#Logical Operators
# and, or and not() they pretty much function like the &&,|| only the not() maybe different

question = input('Do you love coding')
if not(question == 'yes'):
    print('Mhen trust me you are missing out')