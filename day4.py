# NVIDIA AI Challenge - Day 4
# Conditional Statements and Loops


# Q1. Even or Odd

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# Q2. Positive, Negative or Zero

n = int(input("\nEnter a number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


# Q3. Largest of Three Numbers

a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("Largest =", a)
elif b > a and b > c:
    print("Largest =", b)
else:
    print("Largest =", c)


# Q4. Print numbers from 1 to 10

print("\nNumbers from 1 to 10:")

for i in range(1, 11):
    print(i)