a=[]
n=int(input("Number of elements in an array/list:"))
print(" Elements of the list/array:")
for x in range(0,n,1):
    ele=int(input())
    a.append(ele)
sum=0
for i in range(0,n,1):
    if a[i]%2==1:
        sum+=a[i]
print(sum)
