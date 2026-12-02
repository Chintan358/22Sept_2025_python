import re

st = "sun in rises skn sn in east"

# k = re.match("in",st)
# k = re.search("in",st)
# k = re.findall("in",st)
# k = re.finditer("in",st)
# print(next(k))
# print(next(k))

# k = re.sub("s","T",st)
# k = re.split(" ",st)
# print(k)


# .
# k = re.findall(".s",st)
# print(k)

# ^
# k = re.search("^in",st)
# print(k)

# $
# k = re.search("east$",st)
# print(k)

#* - 0 or more
# + 1 or more
# ? 0 or 1
# k = re.findall("su*k*n",st)
# print(k)



# k = re.findall("[0-9a-z]","python1231!")
# print(k)

# k = re.finditer(r"\bpython\b","python java 12python31!")
# print(next(k))

# k = re.search(r"[0-9]{10}","1234567890")
# print(k)

email = input("enter email : ")
k = re.search(r"^[a-z0-9-_]+@[a-z]+\.[a-z]{2,4}$",email)
if k is None:
    print("invalid email")
else:
    print(email)