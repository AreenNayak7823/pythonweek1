def even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"

def prime(num):
    if num <= 1:
        return "Not Prime no."
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return "Not Prime no."
    return "Prime no."

n = int(input("Enter a number: "))
print(f"{n} is {even_odd(n)}")
print(f"{n} is {prime(n)}")
