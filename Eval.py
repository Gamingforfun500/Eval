Eq = "12+34*-5-6/8"
print(eval(Eq))
ListEq = [] 
location = 0
for i in Eq: 
    if i == "+": 
        ListEq.append("+")      
    if i == "-":
        ListEq.append("-")
    if i == "*":
        ListEq.append("*")
    if i == "/":
        ListEq.append("/")
    if i.isdigit():
        ListEq.append(i)
print(ListEq)

for i in range(len(ListEq)):
    if ListEq[i].isdigit() and ListEq[i+1].isdigit():
        ListEq[i] = ListEq[i].join(ListEq[i+1])
        location = i


"""
ListEq.append(float(Eq[location:])) 

if Eq[-2] == "-":
    ListEq[-1] = ListEq[-1] * -1
print(ListEq) 
l = 0
pos = 0
ans = 0
while l < len(ListEq):
    if type(ListEq[l]) == float:
        l += 0
    elif "/" in ListEq[l]:
        pos = l
        ans = ListEq[pos-1] / ListEq[pos+1]
        ListEq.pop(pos+1)
        ListEq.pop(pos)
        ListEq[pos-1] = ans
        print(ListEq)
        l = 0
    else:
        print("kringus")
    l += 1

l = 0

while l < len(ListEq):
    if type(ListEq[l]) == float:
        l += 0
    elif "*" in ListEq[l]:
        pos = l
        ans = ListEq[pos-1] * ListEq[pos+1]
        ListEq.pop(pos+1)
        ListEq.pop(pos)
        ListEq[pos-1] = ans
        print(ListEq)
        l = 0
    else:
        print("kringus")
    l += 1

l = 0

while l < len(ListEq):
    if type(ListEq[l]) == float:
        l += 0
    elif "+" in ListEq[l]:
        pos = l
        ans = ListEq[pos-1] + ListEq[pos+1]
        ListEq.pop(pos+1)
        ListEq.pop(pos)
        ListEq[pos-1] = ans
        print(ListEq)
        l = 0
    else:
        print("bingus")
    l += 1
l = 0

while l < len(ListEq):
    if type(ListEq[l]) == float:
        l += 0
    elif "-" in ListEq[l]:
        pos = l
        ans = ListEq[pos-1] - ListEq[pos+1]
        ListEq.pop(pos+1)
        ListEq.pop(pos)
        ListEq[pos-1] = ans
        print(ListEq)
        l = 0
    else:
        print("kringus")
    l += 1

l = 0
"""