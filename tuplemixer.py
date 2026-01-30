t1 = (1, 2, 3)
t2 = ('a', 'b', 'c')
result=[]
for a,b in zip(t1,t2):
    result.append((a,b))
print(result)
