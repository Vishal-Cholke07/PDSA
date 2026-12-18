arr = [10,2,0,5,1,0,-1,1,9,0,-20,8,0,89,-10,0,8,0]



def better(arr):
    largest = float('-inf')
    slargest = float('-inf')
    n = len(arr)

    for i in range(n):
        largest = max(largest,arr[i])

    for i in range(n):
        if arr[i]>slargest and arr[i]!=largest :
            slargest = arr[i]

    return (slargest)

def optimal(arr):
    largest = float('-inf')
    slargest = float('-inf')
    n = len(arr)

    for i in range (n):
        if arr[i]>largest :
            slargest = largest
            largest = arr[i]

        elif arr[i] > slargest and arr[i] != largest :
            slargest = arr[i]
    return slargest
    
print(optimal(arr))