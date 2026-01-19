target = 5
i = 0
j = 0
m = 0
def binarysearch(arr):
    i = 0
    j = len(arr) - 1
    while i < j:
        m = (i+j) // 2
        if arr[m] < target:
            i = m+1
        else:
            j = m
    return i

print(binarysearch([3, 4, 5, 5, 5, 5, 6, 7, 8, 8]))