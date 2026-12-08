# Binary Search — find a target's index in a sorted array in O(log n).
# 2026-10-30. Caught and fixed a real indentation bug myself: `return -1`
# was one level too deep (inside the while loop), so it exited after the
# very first non-match instead of letting the loop actually keep halving
# the range. Found it by tracing binary_search(arr, 25) by hand. See
# notes/03-binary-search.md for the full trace.

arr = [1, 3, 5, 7, 9, 11, 13, 17, 21, 25]

def binary_search(arr, key):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == key: return mid
        elif arr[mid] < key: left = mid + 1
        else: right = mid - 1
    return -1

print(binary_search(arr, 25))   # 9  (last element)
print(binary_search(arr, 1))    # 0  (first element)
print(binary_search(arr, 13))   # 6  (middle element)
print(binary_search(arr, 4))    # -1 (not in the array)
print(binary_search(arr, 100))  # -1 (not in the array)

