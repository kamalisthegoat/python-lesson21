dict2 = {"hi" : 1, "ig":3, "fah": 3, "nnd" : 6, "ko" : 9}

print("the original disctionary = ", dict2)

l = 3

fa = 0
for key in dict2:
    if dict2[key] == l:
        fa = fa+1

print("the frequency of", l, "has occured", fa)

