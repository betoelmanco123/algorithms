arr = [4,76,8,1,7,213,21,-100]

sorted_list = []
#the classic loop that iterates over every position
for i in range(len(arr)):
    #the case when the element is not inserted at any position
    changed = False
    #iterates over every element in the sorted_list
    for k in range(len(sorted_list) , 0, -1):
        #compare the element we are current on with te element of the sorted_list
        if arr[i] > sorted_list[k-1]:
            #insert the element in the correspond position if its needed
            sorted_list.insert(k ,arr[i])
            changed = True
            break
    #if the element didnt get inserted then we insert it at the posion 0
    if not changed:
        sorted_list.insert(0, arr[i])
print(sorted_list)
     
                