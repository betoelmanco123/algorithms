arr = [4, 76, 8, 1, 7, 21, 8, 4, -100]

def quick(array):
    if len(array) == 1:
        return array
    pivote = len(array) // 2
    left = []
    right = []
    for i in range(len(array)):
        if i == pivote:
            continue
        if array[i] < array[pivote]:
            left.append(array[i])
        else:
            right.append(array[i])
    return quick(left) + quick(right)

print(quick(arr))