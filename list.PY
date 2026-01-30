"""Unique Collector
Input a list of numbers with duplicates. Return a list of unique values without using set()."""
my_list=[1,3,4,2,3,6,7,5,4,3,6]
new_list=[]
for i in my_list:
    if(i not in new_list):
        new_list.append(i)
print(new_list)
