def validate_age(age):
    if age < 0 or age > 100:
        raise ValueError
    else:
        print(f"This person is {age} years old.")

try:
    num1 = int(input("How old is the person in question? "))
    validate_age(num1)
except ValueError:
    print("Error: Given age is outside of age range.")

# This code works on a basic level



