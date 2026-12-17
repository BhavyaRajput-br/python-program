#9. Capitalize first letter of each word without title()
s = input("Enter a sentence: ")

words = s.split()
result = []

for word in words:
    result.append(word[0].upper() + word[1:].lower())

print(" ".join(result))