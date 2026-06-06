L = [1,2,3,4,5,6,7,8,9,0,1,2,3,4,5,6,7,8,9,]
sum = 0
for item in L:
    sum = sum+item
print("the sum of all the items is : ",sum)

avg = sum/len(L)
print("The avg of all the numbers is ", avg)

L.sort()
print("The minimum value is ",L[0])
print("the maximum value is ",L[-1])

#hahahahahahaha