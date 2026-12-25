MESSY_DATA = "968-Maria, ( D@t@ Engineer );; 27y  "

first_split = MESSY_DATA.split(",")
second_split = first_split[1].split(";;")

name = first_split[0]
role = second_split[0]
age = second_split[1]

tmp = name.split("-")
print(tmp)

name = name.replace("968-", "")
role = role.replace("@", "a").lstrip(" (").rstrip(")").strip()
age = age.strip().replace("y", "")

print(f"Name: {name} | Role: {role} | Age: {age}")

print("Wow")
