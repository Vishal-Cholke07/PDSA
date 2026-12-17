def linearSearch(arr , target):
    for index in range(len(arr)):
        if arr[index] == target:
            return index
    return -1

arr = [2, 4, 0, 1, 9]
target = 1
result = linearSearch(arr, target)
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found in the array.")
    