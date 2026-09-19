def factors(n):
    f1 =[]
    for i in range(1,n+1):
        if(n%i)==0:
            f1.append(i)
    return f1

def prime(n):
    return (factors(n)==[1,n])

n = int(input("Enter the number : "))
print(prime(n))

# List of prime numbers upto m

def primeupto(m):
    lst=[]
    for i in range (1,m+1):
        if prime(i):
            lst.append(i)
    return lst

print(primeupto(100))

# First k prime numbers

def firstprimes(k):
    (count,i,p1) =(0,1,[])

    while(count<k):
        if prime(i):
            (count,p1) =(count+1 ,p1+[i])
        i=i+1
    return p1

print(firstprimes(20))