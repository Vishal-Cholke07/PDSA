n = int(input("Enter number to check : "))

num = n
rev =0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if (rev == n):
    print("Number is palindrome")
else:
    print("Number is not palindrome")

