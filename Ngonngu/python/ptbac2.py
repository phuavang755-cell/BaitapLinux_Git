import math

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
c = float(input("Nhap c: "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Phuong trinh vo so nghiem")
        else:
            print("Phuong trinh vo nghiem")
    else:
        print(f"Phuong trinh bac nhat: x = {-c / b}")
else:
    delta = b * b - 4 * a * c
    if delta < 0:
        print("Phuong trinh vo nghiem (delta < 0)")
    elif delta == 0:
        print(f"Phuong trinh co nghiem kep: x1 = x2 = {-b / (2 * a)}")
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"Phuong trinh co 2 nghiem phan biet: x1 = {x1}, x2 = {x2}")
