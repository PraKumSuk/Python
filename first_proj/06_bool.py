# Some boolean True values - any content mostly returns True
print("Some boolean True values - any content mostly returns True")
a = 200
b = 33

if a > b :
  print(True)
else :
  print(False)

print(bool("Hello")) # returns True

print(bool(15)) # returns True

x = "Hello"
y = 15

print(bool(x)) # returns True

print(bool(y)) # returns True

bool("abc")
bool(123)
bool(["apple", "cherry", "banana"])

# Some samples that return False
print("Some samples that return False")
print(bool(False))
print(bool(None))
print(bool(0))
print(bool(""))
print(bool(()))
print(bool([]))
print(bool({}))

# Classes can also return False if they implement a __len__ function that returns 0 or False
print ("Classes can also return False if they implement a __len__ function that returns 0 or False")
class myclass():
  def __len__(self):
    return 0

myobj = myclass()
print(bool(myobj))

# Functions can return a Boolean Value
print ("Functions can return a Boolean Value")
def myFunction() :
  return True
print(myFunction())

def myFunction() :
  return True

if myFunction():
  print("YES!")
else:
  print("NO!")

# Check if an object is an integer or not
x = 200
print(isinstance(x, int))
