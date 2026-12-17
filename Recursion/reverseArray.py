arr = [1,2,3,4,5,6,7,8,9,0]

left = 0
right = len(arr) -1

def swap(left, right):

    if left >= right:
        print(arr)
        return 

    arr[left],arr[right] = arr[right],arr[left]
    swap(left+1,right-1)

swap(left,right)