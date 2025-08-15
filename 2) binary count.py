n=int(input("An integer value:"))
binary=bin(n)
sum=0
for i in binary:
    if i=='1':
        sum+=1
print("Number of one in its binary value:",sum)
