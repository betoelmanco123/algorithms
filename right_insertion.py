arr = [4, 76, 8, 1, 7, 213, 21, 8, 4, -100]
# the classic loop that iterates over every position
for i in range(len(arr)):
    # iterates over every element in the sorted_list
    for k in range(i, 0, -1):
        # compare the element we are current on with te element of the sorted_list
        if arr[i] >= arr[k - 1]:
            # insert the element in the correspond position if its needed
            arr.insert(k, arr[i])
            arr.pop(i + 1)
            break
    # if the element didnt get inserted then we insert it at the posion 0
    else:
        arr.insert(0, arr[i])
        arr.pop(i + 1)
print(arr)
