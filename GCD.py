# USING list

def gcd(m,n):
    cf=[]
    for i in range(1, min(m,n)+1):
        if(m%i) == 0 and (n%i) == 0:
            cf.append(i)
    return (cf[-1])

# Using Variable

def gcd2(m,n):
    
    for i in range(1, min(m,n)+1):
        if(m%i) == 0 and (n%i) == 0:
            mrcf = i
    return (mrcf)

print(f"The Greatest Comman Divisor is : {gcd(12,20)}")
print(f"The Greatest Comman Divisor is : {gcd(12,20)}")

