# Tail Recursion

n = int(input("Enter number : "))
i=1


def tail(i,n):
    if i > n:
        return

    print(i)
    tail(i+1,n)

tail(i,n)
print("-"*50) 

def head(n):
    if n==0:
        return

    head(n-1)
    print(n)

head(n)