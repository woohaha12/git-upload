def merge_sort(arr):

    if len(arr) <= 1:
        return arr
    
    # 분할(Divide)
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # 정복(Conquer)
    left = merge_sort(left)
    right = merge_sort(right)
    
    # 결합(Combine)
    return merge(left, right)

def merge(left, right):

    merged = list()
    while left and right:
        if left[0] < right[0]:
            merged.append(left.pop(0))
        else:
            merged.append(right.pop(0))
    
    if left:
        merged += left
    if right:
        merged += right

    return merged