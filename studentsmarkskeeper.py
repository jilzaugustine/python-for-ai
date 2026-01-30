"""Create a dictionary of 5 students with their marks.
Print:

the topper

the average

all students with marks above the average"""

marks={
    "Jilce":70,"Ram":85,"shilpa":55,"Vivek":89,"Gaurav":68}
topper=max(marks,key=marks.get)
print(topper)
average=sum(marks.values())/len(marks)
print(average)
for name,score in marks.items():
    if score>average:
        print(name)