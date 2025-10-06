
my_list = []


my_list.append(20)
my_list.append(30)
my_list.append(40)
print("After appending:", my_list)


my_list.insert(1, 15)
print("After inserting 15 at position 2:", my_list)


my_list.extend([50, 60, 70])
print("After extending with [50, 60, 70]:", my_list)


my_list.pop()  
print("After removing last element:", my_list)


my_list.sort()
print("After sorting in ascending order:", my_list)


index_of_30 = my_list.index(30)
print("Index of value 30:", index_of_30)

print("Final my_list:", my_list)