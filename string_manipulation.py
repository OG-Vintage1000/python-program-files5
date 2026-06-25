sentence = input("Let's get a sample sentence: ")

print(f"The upper case version of the given word is: {sentence.upper()}")
print(f"The given word backwards is: {sentence[::-1]}")
# Looked up code

num_vowels = sentence.count("a") + sentence.count("e") + sentence.count("i") + sentence.count("o") + sentence.count("u")
print(f"The total number of vowels is {num_vowels}")

print(f"Let's add some hyphens to our sentence: {sentence.replace(" ", "-")}")