def print_to_100(n):
    if n > 100:
        return
    print (n)
    print_to_100(n + 1)

def fac (n):
    if n == 0:
        return 1
    return n * fac(n - 1)


n = int(input("Enter a number: "))
print_to_100(n)
factorial = fac(n)
print ("Factorial of", n, "is", factorial)

