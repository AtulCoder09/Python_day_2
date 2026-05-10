friends = ["Aplle", "Orange", "Asksha", 5, 345.06, False, "Rohan"]
print(friends)


friends.append("Atul")  # Adds an item to the end of the list
print(friends) 

friends.reverse()  # Reverses the order of the list
print(friends)

friends.insert(2, "Mango")  # Inserts an item at a specified index
print(friends)  

friends.remove(5)  # Removes the first occurrence of a specified value
print(friends)

l1 = [1, 5, 3, 2, 4]
l1.sort()  # Sorts the items of the list in place (only works if all items are of the same type)
l1.insert(2, 6)  # Inserts an item at a specified index
print(l1)
l1.sort(reverse=True)  # Sorts the items of the list in reverse order
print(l1)

li = [1, 5, 3, 2, 4]
li.pop(3)  # Removes and returns the item at the specified index
print(li)