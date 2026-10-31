# set are unordered, unique collections (no duplilcates)

s = {3, 53, 2, 43}

print(s, type(s))
# print(s[2]) # you are not allowed to do something like this

# s.add(32)
# print(s)
# s.remove(2)
# print(s)
# s.discard(322) # no error if element not found
# s.remove(32) # through error if element not found
# print(s)
# s.pop() # remove random element
# print(s)

# Set operations 
a = {2, 32, 1}
b = {32, 4, 2, 55, 1}

c = a.union(b)
print(c)

d = a.intersection(b)
print(d)

e = b.difference(a)
print(e)

# Use Case -: Sets are great for eliminating duplicate values
