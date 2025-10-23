array = [4, 3, 9, 14, 10, 25, 34]


def merge_sort(arr):
    if len(arr) == 1:
        return arr
    value = len(arr) // 2
    one = arr[:value]
    two = arr[value:]
    branch_1 = merge_sort(one)
    branch_2 = merge_sort(two)

    return merge(branch_1, branch_2)


def merge(arr_1, arr_2):
    result = []
    i = 0
    j = 0

    while i < len(arr_1) and j < (len(arr_2)):
        if arr_1[i] < arr_2[j]:
            result.append(arr_1[i])
            i += 1
        else:
            result.append(arr_2[j])
            j += 1
    result.extend(arr_2[j:])
    result.extend(arr_1[i:])

    return result


result = merge_sort(array)
print(result)
