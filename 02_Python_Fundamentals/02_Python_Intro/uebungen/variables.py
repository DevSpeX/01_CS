name = "Jenny"
# type str

age = 35

height = 1.74

print(name, age, height)

print("Type name", type(name))
print("Type age", type(age))
print("Type hight", type(height))


age_str = str(age)

print(age_str, type(age_str))


# not_a_number = "bla"
# cast_number = int(not_a_number)
# print(type(not_a_number))
# print(type(cast_number))

print("My name is " + name + " and I am " + str(age) + " years old.")

print(
    "My name is {} and I am {} years old.".format(name, age),
)

print(f"My name is {name} and I am {age - 1} years old.")

print("My name is", name, "and I am", age, "years old.")
