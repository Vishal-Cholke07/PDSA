def merge(arr1,arr2):
    result = []
    i,j = 0,0
    n= len(arr1) 
    m = len(arr2)

    while i<n and j<m :
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i+=1
        else:
            result.append(arr2[j])
            j+=1

    if i<n:
        while i < n :
            result.append(arr1[i])
            i+=1

    if j<m:
        while j < m :
            result.append(arr2[j])
            j+=1
            
    return result

def mergeSort(arr):
    if len(arr) <=1 :
        return arr

    mid = len(arr) // 2
    arr1 = arr[:mid]
    arr2 = arr[mid:]

    left = mergeSort(arr1)
    right = mergeSort(arr2)

    return merge(left,right)

arr = [4,5,6,15,16,48,496,96,44,64,42,84,52,-4,88]
res = mergeSort(arr)
print(res)