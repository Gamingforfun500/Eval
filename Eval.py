Eq = "12+34*-5-6/8"
print(eval(Eq))
ListEq = [] 
location = 0
for i in range(len(Eq)): 
    if Eq[i] == "+": 
        ListEq.append(float(Eq[location:i])) 
        ListEq.append(Eq[i]) 
        location = i+1
    if Eq[i] == "-":
        ListEq.append(float(Eq[location:i]))
        ListEq.append("+")
        location = i
    if Eq[i] == "*":
        ListEq.append(float(Eq[location:i]))
        ListEq.append(Eq[i])
        location = i+1
    if Eq[i] == "/":
        ListEq.append(float(Eq[location:i]))
        ListEq.append(Eq[i])
        location = i+1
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