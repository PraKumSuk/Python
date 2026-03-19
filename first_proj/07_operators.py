print(10 + 5)

sum1 = 100 + 50      # 150 (100 + 50)
sum2 = sum1 + 250    # 400 (150 + 250)
sum3 = sum2 + sum2   # 800 (400 + 400)

# Assignment Operators
# variable operator= value =====> variable operator value
print("variable operator= value =====> variable operator value")
x = 5	# x = 5	
x += 3	# x = x + 3	
x -= 3	# x = x - 3	
x *= 3	# x = x * 3	
x /= 3	# x = x / 3	
x %= 3	# x = x % 3	
x //= 3	# x = x // 3	
x **= 3	# x = x ** 3	
# x &= 3.0	# x = x & 3	
# x |= 3	# x = x | 3	
# x ^= 3	# x = x ^ 3	
# x >>= 3	# x = x >> 3	
# x <<= 3	# x = x << 3	
print(x := 3)	# x = 3
print(x)

# Walrus Operator
print("Walrus Operatorrrrrrrrrrrrrrrrrrrrrrrrrr")
numbers = [1, 2, 3, 4, 5]

if (count := len(numbers)) < 3:
    print(f"List has {count} elements")

# Comparison Operators
print("Comparison Operators")
x = 5
y = 3
print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

print("Chain of comparisons and logical operators")
x = 5
print(1 < x < 10)
print(1 < x and x < 10)

x = 5
print(not(x > 3 and x < 10))

# Identity Operators is and is not
print("is operator returns true if both variables are the same object")
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

print("is not operator returns true if both variables are not the same object")
x = ["apple", "banana"]
y = ["apple", "banana"]
print(x is not y)

# is and ==
print("is checks if points to the same object in memory, while == checks if the values are the same")
x = [1, 2, 3]
y = [1, 2, 3]

print(x == y)
print(x is y)

# in and not in operators
print("in operator returns true if a sequence with the specified value is present in the object")
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)

fruits = ["apple", "banana", "cherry"]
print("pineapple" not in fruits)

text = "Hello World"
print("H" in text)
print("hello" in text)
print("z" not in text)

# bitwise operators
print("bitwise operators")
x = 6 # i.e. 0000000000000110
y = 3 # i.e. 0000000000000011

print ("& Sets each bit to 1 if both bits are 1")
print (x & y) # i.e. 2 = 0000000000000010

# OR	Sets each bit to 1 if one of two bits is 1	x | y
# XOR	Sets each bit to 1 if only one of two bits is 1	x ^ y   
# NOT	Inverts all the bits	~x
# Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off	x << 2
# Signed right shift	Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off	x >> 2