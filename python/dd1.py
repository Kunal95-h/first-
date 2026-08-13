
print()
x = 2
y = 4
z = 10
a = False
b = True
c = True
d = True
e = 7
f = 7
g = False

result = not x + y * 3 > z and not (a or b) != c or d and e < f or not g
print(x + 4 * 3 > z and not (a or b) != c or d and e < f or not g)
print(2 + 4 * 3 > z and not (a or b) != c or d and e < f or not g)
print(2 + 12 > z and not (a or b) != c or d and e < f or not g)
print(14 > z and not (a or b) != c or d and e < f or not g)
print(14 > 10 and not (False or True) != True or True and 7 < 7 or not False)
print(True and not (False or True) != True or True and 7 < 7 or not False)
print(True and not True != True or True and 7 < 7 or not False)
print(True and False or True and 7 < 7 or not False)
print(False or True and 7 < 7 or not False)
print(False or True and False or not False)
print(False or False or not False)
print(False or False or True)
print(True)                     
  
  
print()
a = 15
b = 3
c = 4
d = True
e = False
f = False
g = True
h = 5
i = 5
j = True

flag = a == b + c * 2 or not d and e or not (f or g) and h != i or not j
print(a == b + c * 2 or not d and e or not (f or g) and h != i or not j)
print(15== 3 + 4 * 2 or not True and False or not (False or True) and 5 != 5 or not True)
print(15== 3 + 8 or not True and False or not (False or True) and 5 != 5 or not True)
print(15== 11 or not True and False or not (False or True) and 5 != 5 or not True)
print(15== 11 or False and False or not (False or True) and 5 != 5 or not True)
print(15== 11 or False and False or not True and 5 != 5 or not True)
print(15== 11 or False and False or False and 5 != 5 or not True)
print(15== 11 or False and False or False and False or not True)
print(15== 11 or False and False or False and False or False)
print(False or False and False or False and False or False)
print(False and False or False and False or False)
print(False or False and False or False)
print(False or False and False)
print(False or False)
print(False)