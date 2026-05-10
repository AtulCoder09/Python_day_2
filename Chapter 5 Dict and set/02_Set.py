# All set method are cover here
a = {1, 2, 3, 4}
b = {1, 2, 3, 4}
c = {3, 4, 5, 6}
d = {5, 6, 7, 8}


# Empty set  
s1 = set()
print(type (s1))


# add (): add one element to set
s2 = {1, 2, 3, 4}
s2.add(5)
print(s2)

# clear(): remove all elements
s3 = {1, 2, 3, 4, 5}
s3.clear()
print(s3)


# copy(): returns all shallow elements
s4 = {1, 2, 3, 4}
s5 = a.copy()
print(s5)


# difference(): element is the set but not in other 
s6 = {1, 2, 3, 4, 5}
s7 = {3, 4, 5, 6, 7}
print(s6.difference(s7))


# difference_update(): remove common element with another set
s8 = {1, 2, 3, 4, 5}
s9 = {3, 4, 5, 6, 7}
s8.difference_update(s9)
print(s8)


# discard(): remove an element an if it is exit 
s10 = {1, 2, 3, 4, 5}
s10.discard(2)
print(s10)


# intersection(): common elenment  between of the set
s11 = {1, 2, 3, 4, 5}
s12 = {3, 4, 5 ,6, 7}
print(s11.intersection(s12))


# intersection_update(): keep only common set
s13 = {1, 2, 3, 4}
s14 = {2, 3, 5, 6}
s13.intersection_update(s14)
print(s13)


# isdisjoint(): return true value if set have common element
s15 = {1,2, 3, 4, 5}
s16 = {6, 7, 8, 9}
print(s15.isdisjoint(s16))


# issubset(): check if all elements are contained in another set
s17 = {1, 2, 3, 4}
s18 = {1, 2, 3, 4, 5, 6}
print(s17.issubset(s17))


# issuperset(): check if this is set contains another set
s19 = {1, 2, 3}
s20 = {1, 2}
print(s19.issuperset(s20))


# pop(): remove and return element 
a1 = {1, 2,3, 4}
a1.remove(3)
print(a1)


# remove(): remove and return element
a2 = {1, 2, 3,4,5 , 6}
a2.remove(5)
print(a2)


# symmetric_diffenerce(): elements either in set but not both 
a3 = {1, 2, 3, 4, 5, 6}
a4 = {3, 4, 5, 6, 7, 8, 9}
print(a3.symmetric_difference(a4))


# symmetric_difference_update(): update the common symmetric
a5 = {1, 2, 3}
a6 = {3, 4, 5, 6}
a5.symmetric_difference_update(a6)
print(a5)


# union(): 
a7 = {1, 2, 3, 3}
a8 = {2,3, 4,5}
print(a.union(b))


# update(): 
a9 = {1, 2}
a9.update([3, 4, 5])
print(a9)

# Here we all  cover methods of  set used in python programming langauge
