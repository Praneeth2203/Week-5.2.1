# calculating factorial of number using non recursion method 
def find_factorial(n):
    if n <= 0:
        return False
    fact = 1
    for i in range(1,n + 1):
        fact = fact*i
    return fact

num = int(input("Enter a number to calculate its factorial:"))
print("factorial of the number", num, "is", find_factorial(num))

