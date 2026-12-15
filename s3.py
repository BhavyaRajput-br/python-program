#Reverse each word in a sentence (not sentence order)
s = input("Enter a sentence: ")

words = s.split()

result = []

for word in words:
    result.append(word[::-1])

print(" ".join(result))