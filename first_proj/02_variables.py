import sys

# Prints python version
print(sys.version)

# To execute python statements directly in terminal
# Open terminal > type python and enter
# now u can get a python run time environment and a >>> cursor
# you can now execute any python instructions or statements here and click enter
# that line of code will be executed instantly
# for e.g. 
# print ("Hello World!!!")
# prints Hello world!!!!
# 2+2
# prints 4
# And now when you want to exit do a ctrl+z or exit()   
# this will exit the python run time environment

# IF statement's condition ends with a colon :
if 5 > 2:
    print("Five is greater than two!") # Indentation of a tab or atleast a space is important here, else it throws a indentation/syntax error

# If with multi line statement
if (-1 < 1):
    print("-1 is lesser than 1")
    print("second line")
    print("third line")
    print("fourth line")

    print("fifth line")

# Variables
a = 1
b = "bbb"
c = 'c'
d = 4.0
e = '5.0'

# semi colon
print("this is an example statement with semi colon");

# double or single quotes
print("this is an example statement with double quote");

# double or single quotes
print("this is an example statement with single quote");

# print multiple sentence in same line using end
# this works like a concatenation symbol
# what ever is given in the end parameter will be added in middle of 1st and 2nd print statements
print("Line 1 : Hello end function to print multiple sentence in same line, with blank space", end=" ")
print("Line 2 I will print on the same line.")

print("Line 1 : Hello end function to print multiple sentence in same line, with spk in middle", end=" spk ")
print("Line 2 I will print on the same line.")

# Combination of string and numbers in print 
print("I am", 35, "years old.") #prints I am 35 years old. i.e. automatically adds space before and after 35

# below will not work in py, can only concatenate str (not "int") to str 
# print("I am " + 45 + " years old.") 

# below prints but does not add space before and after 45
print("I am" + "45" + "years old.") 

# Variables need not be defined with any keyword like var
x = 5
print("Value of int variable x is : ", x)
x = 4
print("Now Value of int variable x is : ", x)
x = "hello boss"
print("Now Value of string variable x is : ", x)

# Type casting
x = str(3)    # x will be '3'
print ("Value of x str is : ", x)
y = int(3)    # y will be 3
print ("Value of y int is : ", y)
z = float(3)  # z will be 3.0
print ("Value of z str is : ", z)

# Get data type
x = 5
y = "John"
print("type of x is : ", type(x)) # prints <class 'int'>
print("type of y is : ", type(y)) # prints <class 'str'>


x = "John"
# is the same as
x = 'John'

# A will not overwrite a
# Variables are case sensitive
a = 4
A = "Sally"

# variable name can start with _
# variable name cannot contain - i.e. total-value is invalid

# Valid variable names
myVariableName = "John"
MyVariableName = "John"
my_variable_name = "John"

# Multiple variable assignment
x, y, z = "Orange", "Banana", "Cherry"
print("Value of x is : ", x)
print("Value of y is : ", y)
print("Value of z is : ", z)

# To assign same value to multiple variables
x = y = z = 'Hello World'
print("Value of x is ::::::::: ", x)
print("Value of y is ::::::::: ", y)
print("Value of z is ::::::::: ", z)

# Array and Collections
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print("Value of x issssss : ", x)
print("Value of y issssss : ", y)
print("Value of z issssss : ", z)

# Array and Collections, assignments and unpack
fruits = ["appleeee", "bananaaaa", "cherryyyy"]
x, y, z= fruits
print("Valueeeee of x is : ", x)
print("Valueeeee of y is : ", y)
print("Valueeeee of z is : ", z)

# Output variables or print
print ("Output variables or print")
x = "Python"
y = "is"
z = "awesome"
print(x, y, z) # automatically adds space before and after words like a sentence

# Concatenation with print statement
print ("Concatenation with print statement")
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)

# Addition
print ("Addition")
x = 5
y = 10
print(x + y)

# Cant add int and string
x = 5
y = "John"
# print(x + y) # Will throw an error

# Function and Global Variables
print("Function and Global Variables")
x = "awesome"

# function named all in lower case, camel case gives error
def myfirstfunc():
  print("Python isssssssssssss " + x)

# Invoking a funtion
myfirstfunc()

# Function and Global  and Local Variables
print ("Function and Global  and Local Variables")
x = "awesomeeee"

def myfunc():
  x = "fantasticcc"
  print("Inside Function. Pythonnn is " + x)

myfunc()

print("Outside Function. Pythonnnn is " + x)

# Global variable defined inside a function
print ("Global variable defined inside a function")
def myfunc():
  global x # defines a global variable
  x = "fannntastic"

myfunc() # invoking the function, which will initialize its value

print("Python's global variable can be defined inside a function too : " + x) # Printing a global variable

# Update global variable inside a function
x = "awesome man"

def myfunc():
  global x # first define x as global variable
  x = "fantastic man" # assign value

myfunc()

print("Python is " + x)

# Global and local variables are different
print ("# Global and local variables are different")
x = 'awesome global'

def myfunc():
  x = 'fantastic local'
  print('local variable x is ' + x)

myfunc()

print('global variable x is ' + x)