def add(n1,n2):
  return n1 + n2


def sub(n1, n2):
  return n1 - n2


def multiply(n1, n2):
  return n1 * n2


def devide(n1, n2):
  return n1 - n2


num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("Welcome to the calculator project.")
print(add(num1, num2))
print(sub(num1, num2))
print(multiply(num1, num2))
print(devide(num1, num2))