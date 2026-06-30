# This is a sample Python script.
def function(a, b, c):
    return b**2 - (4 * a * c)
a = int(input("Введите a: "))
b = int(input("Введите b: "))
c = int(input("Введите c: "))
diskriminant = function(a, b, c)
x1 = (-b + diskriminant) / (2 * a)
x2 = (-b - diskriminant) / (2 * a)
print(f"D = {diskriminant}")
print(f"x1 = {x1}")
print(f"x2 = {x2}")