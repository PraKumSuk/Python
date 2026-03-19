
print("Hello")
print('Hello')

print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

a = "Hello"
print(a)

# multi line string
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)

# String as an array by default
print("String as an array by default")
a = "Hello, World!"
print(a[1]) # starts with 0

print("the first for looop?")
for x in "banana is healthy": # for loop condition ends with :
  print(x)

a = "Hello, World!"
print("length of string a is : ", len(a))

print("first if condition")
txt = "The best things in life are free!"
print("free" in txt)

txt = "The best things in life are free!"
if ("free" in txt): # if condition ends with : 
  print("Yes, 'free' is present.")

txt = "The best things in life are free!"
print("expensive" not in txt)

txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")

# string slicing
b = "Hello, World!"
print(b[2:6]) #dont print 6th char it only means till 6th

# Start from 0
b = "Hello, World!"
print(b[:5])

# Print till end
b = "Hello, World!"
print(b[2:])


b = "Hello, World!"
print("Now with minus string indexes......................")
print(b[0:]) # 0 means from start
print(b[0:-1]) # remove -1 from right
print(b[0:-2]) # remove -2 from right

print("Now tweaking at the start.......")
print(b[-2:]) # -2 characters rotate i.e. 0 is the first char. now -1 means from last char
print(b[-3:]) # -3 characters rotate i.e. 0 is the first char. now -1 means from last char
print(b[-4:]) # -3 characters rotate i.e. 0 is the first char. now -1 means from last char

print(b[-4:-3]) # -3 characters rotate i.e. 0 is the first char. now -1 means from last char


# string case changes
print("string case changes")
a = "Hello, World!"
print(a.upper())

a = "Hello, World!"
print(a.lower())

# string remove spaces trim or strip spaces from EDGES ONLY
a = " Hello, World! "
print(a.strip()) # returns "Hello, World!"

# String replace
a = "Hello, World!"
print(a.replace("H", "J"))

# String split
a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']

# String concat
a = "Hello"
b = "World"
c = a + b
print(c)

a = "Hello"
b = "World"
c = a + " " + b
print(c)

# String formatting
age = 36
# invalid
# txt = "My name is John, I am " + age # Invalid cannot concatenate string and integer

# valid
txt = f"My name is John, I am {age}" # f means format i.e. while formatting print the string and process a variable value here {age}
print(txt)

print("Another example of formatting text with dynamic value.......")
price = 59
cricketBatPriceStatement = f"The price is of the cricket bat is {price} dollars"
print(cricketBatPriceStatement)

# decimal value in dynamic statement
price = 59
txt = f"The actual decimal price is {price:.2f} dollars" # .2f like dot 2 floating decimal points
print(txt)

# mathematical value in a statement
txt = f"The price post calculation is {20 * 59} dollars"
print(txt)

print("The escapae character ")
txt = "We are the so-called \"Vikings\" from the north." # double quotes within double quotes

# Create the variable
txt = "Hello, World!"

# Print characters from index 2 to 5
print(txt[2:5])

# Print in upper case
print(txt.upper())

# Create the name variable
name = "Python"

# Print using an f-string
statement = f"I love {name}"
print(statement)