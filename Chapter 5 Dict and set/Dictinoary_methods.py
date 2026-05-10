# data is in dictinory set
data = {"Name" : "Atul",
        "Age" : 21,
        "City": "Pune",
        }


# copy() return a shallow copy
data1 = data
data1.copy()
print(data1)

# item() return the key value pairs
data3 = data
print(data3.items())

#keys() return all keys
data4 = data
print(data4.keys())

# values() return all values
data5 =  data
print(data5.values())

# pop() remove and return value for a kay
data6 = data
print(data6.pop("Age"))

# popitem() remove and last intrested  pair
data7 = data 
item = data7.popitem()
print(item)

# Setdefault() retuen value , insert default if kay not found
data8 = data
data8.setdefault("Class", 4)
print(data8) 

# update() return in the dictionary adn update
students = {"name", "Atul"}
students.update({"age":21, "city":"pune"})
print(students)

# clear() remove all item from dictionary
data2 = data 
data2.clear()
print(data2)

# fromkeys create a new dictinaory
keys = ["name", "age", "city"]
d = dict.fromkeys(keys, None)
print(d)

# get() return the value for a key safely
student = {"Name" : "Atul"}
print(student.get("Name"))
print(student.get("Age"))
print(student.get("City"))

