a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = a
y = b

while b != 0:
    a, b = b, a % b

gcd = a
lcm = abs(x * y) // gcd if gcd != 0 else 0

print("GCD:", gcd)
print("LCM:", lcm)