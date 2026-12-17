
def quickSort(arr, l, r):

    if (r-l <= 1):
        return(arr)
    
    (pivot,lower,upper) = (arr[l],l+1,l+1)

    for i in range(l+1, r):
        if arr[i] >pivot:
            upper+=1
        else:
            arr[i],arr[lower] = arr[lower],arr[i]
            (lower,upper)=(lower+1,upper+1)

    arr[l],arr[lower-1] = arr[lower-1],arr[l]
    lower -=1
    quickSort(arr, l, lower)
    quickSort(arr,lower+1,upper)

arr = [10,2,3,15,6,8,14,40,1,3,20,21,20]
quickSort(arr,0,len(arr))
print(arr)

