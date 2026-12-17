arr = [4,5,6,15,16,48,496,96,44,64,42,84,52,-4,88]

def selectionSort1(arr):

    n = len(arr)
    for i in range(n):
        min_ind = i
        for j in range(i+1,n):
            if arr[min_ind] > arr[j]:
                min_ind = j
        arr[i],arr[min_ind] = arr[min_ind],arr[i]

def selectionSort2(arr):

    n = len(arr)
    for i in range(n):
        max_ind = i
        for j in range(i+1,n):
            if arr[max_ind] < arr[j]:
                max_ind = j
        arr[i],arr[max_ind] = arr[max_ind],arr[i]    

selectionSort1(arr)
print(arr)
selectionSort2(arr)
print(arr)