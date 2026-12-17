mrg_group={101,102,103,106}
aft_group={103,104,105,106}
print("Union = ",mrg_group | aft_group)
print("Intersection= ",mrg_group & aft_group)
a=mrg_group-aft_group
print("Morning only= ",a)
b=aft_group-mrg_group
print("afternoon only= ",b)
print("Symmetric differences= ",a | b)
print()

print("Union = ",mrg_group.union(aft_group))
print("Intersection= ",mrg_group.intersection(aft_group))
print("Morning only= ",mrg_group.difference(aft_group))
print("afternoon only= ",aft_group.difference(mrg_group))
print("Symmetric differences= ",mrg_group.difference(aft_group).union(aft_group.difference(mrg_group)))
print()

print("Comparision: ")
print("Union: ",mrg_group | aft_group==mrg_group.union(aft_group))
print("Intersection= ",mrg_group & aft_group==mrg_group.intersection(aft_group))
print("Morning only= ",a==mrg_group.difference(aft_group))
print("afternoon only= ",b==aft_group.difference(mrg_group))
print("Symmetric differences= ",a | b==mrg_group.difference(aft_group).union(aft_group.difference(mrg_group)))
print("Morning group - Afternoon group equals to Afternoon group - Morning Group: ",mrg_group.difference(aft_group)==aft_group.difference(mrg_group))
