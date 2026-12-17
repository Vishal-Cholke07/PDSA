"""An Armstrong number is a number whose sum of its digits, each raised to the power of the total number of digits,
is equal to the original number.
Example: 153 (1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153) """

n = int(input("Enter number to check : "))

def isArmstrong(n):
    num = n
    nod = len(str(num))
    total = 0
    while num > 0:
        digit = num % 10
        total = total + (digit ** nod)
        num = num // 10

    return (total == n)

print(isArmstrong(n))

