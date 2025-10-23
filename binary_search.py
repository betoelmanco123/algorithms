array = [i for i in range(100)]

high = len(array)
low = 0

target = 37

found = False
while not found:
    temp = (high - low) // 2
    current = low + temp

    if array[current] == target:
        print(f"Element found in position {current}")
        found = True
    elif array[current] < target:
        low = temp + low
    elif array[current] > target:
        high = low + temp
print(array[current])
