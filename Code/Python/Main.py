x = 50
y = x

print(f"x ID = {id(x)}")
print(f"y ID = {id(y)}")
print(f"x = {x}")
print(f"y = {y}")

x = 50

print(f"x ID = {id(x)}")
print(f"y ID = {id(y)}")
print(f"x = {x}")
print(f"y = {y}")

print(f"x TYPE = {type(x)}")

print(f"Bits needed to store value x: {x.bit_length()}")