arr = [4,5,6,15,16,48,496,96,44,64,42,84,52,-4,88]

def bubbleSort(arr):
    n = len(arr)
    for i in range (n):
        for j in range(n-i-1):
            if arr[j+1] < arr[j]:
                arr[j],arr[j+1] = arr[j+1],arr[j]

bubbleSort(arr)
print(arr)