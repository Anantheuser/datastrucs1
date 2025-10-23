dict = {1 : "apple", 2 : "banana", 3 : "cherry", 4 : "date"}

print("the existing dictionary: ", dict)
print("the length of it is: ", len(dict))

print("first element is: ", dict[1])

dict[4] = "papaya"
print("after adding an item: ", dict)

dict[5] = "fig"
print("after adding an item: ", dict)

dict.pop(5)
print("aftr removing an item: ", dict)

print("to access a certan value: ", dict.get(3))

dict.clear()
print("after clearing the dictionary: ", dict)