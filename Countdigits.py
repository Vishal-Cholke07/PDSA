n= int(input("Enter a number: "))
num = n
count = 0
while num>0:
    count+=1
    num = num // 10
print("Number of non-zero digits in", n, "is:", count)

from math import *


def count_digits(n):
    return int(log10(n) + 1)