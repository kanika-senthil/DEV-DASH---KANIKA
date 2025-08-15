og=input("Primary string:")
an=input("Anagram of primary string:")
sorted_og=sorted(og)
sorted_an=sorted(an)
if(sorted_og==sorted_an):
    print("YES")
else:
    print("NO")
