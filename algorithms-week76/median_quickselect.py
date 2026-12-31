import random

def quickselect(arr, k):
    arr = list(arr)
    left, right = 0, len(arr) - 1
    while True:
        if left == right:
            return arr[left]
        pivot = arr[random.randint(left, right)]
        i, j = left, right
        while i <= j:
            while arr[i] < pivot:
                i += 1
            while arr[j] > pivot:
                j -= 1
            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1
        if k - 1 <= j:
            right = j
        elif k - 1 >= i:
            left = i
        else:
            return arr[k - 1]

n = 10
A = [8, 33, -17, 19, -6, -32, 10, 27, 20, 14]
k = 5

print(quickselect(A, k))
