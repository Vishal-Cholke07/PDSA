arr = [1,1,1,2,2,2,3,3,3,4,5,5,6,7,8,8,9]

def removeDuplicates(arr):
    n = len(arr)

    if n == 1:
        return 1

    i=0
    j=i+1

    while j <n :
        if arr[i] != arr[j]:
            i+=1
            arr[i],arr[j] = arr[j],arr[i]
        
        j+=1

removeDuplicates(arr)
print(arr)
