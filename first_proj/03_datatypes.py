# str
x = "Hello World"		
print("X is of type : ", type(x), "and the value is : ", x, '\n')

# int
x = 20	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# float	
x = 20.5	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# complex
x = 1j		
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# list	(mutable - changeable, in square braces)
x = ["apple", "banana", "cherry"]	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# tuple	(immutable - cant change, in normal paranthesis)
x = ("apple", "banana", "cherry")	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# range .................. may be no longer i=0 i<n i++ :P
x = range(6)		
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# dict (key value pair, Map is now dict, mutable, no duplicate key, immutable keys).......dict is with flower brace
x = {"name" : "John", "age" : 36}	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# set	.......set is with flower brace
x = {"apple", "banana", "cherry"}	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# frozenset	.......IMMUTABLE frozenset is with flower brace
x = frozenset({"apple", "banana", "cherry"})	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# bool
x = True #should always be True, true gives compilation error
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# bytes
x = b'01'	#byte always start with a letter b followed by a string?
print("X is of type : ", type(x), "and the value is : ", x,  '\n') #while printing it prints b as well?

# bytearray	starts with bytearray(sizehere)
x = bytearray(5)	
print("X is of type : ", type(x), "and the value is : ", x,  '\n')

# memoryview
x = memoryview(bytes(5))		
print("X is of type : ", type(x), "and the value is : ", x,  '\n')
data = bytearray(b'Hello') # Create a mutable bytearray
mv = memoryview(data) # Create a memory view of the bytearray
print(mv[0]) # Output: 72 # Access data (returns the ASCII value of 'H', which is 72)

# Modify the original data through the memory view
# Change ASCII value of 'e' (101) to 'i' (105)
mv[1] = 105
print(data) # Output: bytearray(b'Hillo')

# Retrieve first 3 characters i.e. 0,1,2 and display
subset = mv[0:3].tobytes()
print(subset) # Output: b'Hil'

# NoneType
x = None		
print("X is of type : ", type(x), "and the value is : ", x,  '\n') # the type is called the NoneType and the value is None
