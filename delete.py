# delete a repeated value by using list in pyhton

a = ["aa","bb","aa","cc","a","bb"]
b = []
for x in a:
    if x in b:
        pass
    else:
        b.append(x)
print(b)g