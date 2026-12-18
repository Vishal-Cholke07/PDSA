
def largest(arr):
    maximum = arr[0]
    n = len(arr)

    for i in range(1,n):
        maximum = max(maximum, arr[i])

    return maximum

arr = [10,2,0,5,1,0,-1,1,9,0,-20,8,0,89,-10,0,8,0]
print(largest(arr))
