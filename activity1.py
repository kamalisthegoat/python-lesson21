#initialise disctionary
test = {'codingal': 2, 'is' : 2, 'best' : 2, 'coding' : 1}

#printing the orginial
print("the original disctionary :" +str(test))

#initialize value
k = 2

#using loop
#selective key values in dictionary
res = 0
for key in test:
    if test[key] == k:
        res = res+1

#printing results
print("the frequency of k is :" + str(res))        