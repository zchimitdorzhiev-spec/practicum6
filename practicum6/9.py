import math

x1 = float(input())
y1 = float(input())
r1 = float(input())
if r1 <= 0:
    print('радиус отрицательный')
    exit()

x2 = float(input())
y2 = float(input())
r2 = float(input())
if r2 <= 0:
    print("радиус отрицательный")
    exit()

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
sum_radii = r1 + r2
diff_radii = abs(r1 - r2)

if distance < diff_radii: #Одна окружность лежит внутри другой, не касаясь
    print("Одна окружность лежит внутри другой, не касаясь")
    if r1 > r2 and distance + r2 < r1:
        print("  (Вторая окружность внутри первой)")
    elif r2 > r1 and distance + r1 < r2:
        print("  (Первая окружность внутри второй)")

elif math.isclose(distance, diff_radii, rel_tol=1e-9): #Внутреннее касание
    print("Окружности имеют внутреннее касание")
    if r1 > r2:
        print("  (Вторая окружность касается первой изнутри)")
    else:
        print("  (Первая окружность касается второй изнутри)")

elif distance < sum_radii and distance > diff_radii: #Пересечение
    print("Окружности ПЕРЕСЕКАЮТСЯ")
    # Дополнительная информация о пересечении
    if distance > max(r1, r2):
        print("  (Каждая окружность проходит через внутреннюю область другой)")
    else:
        print("  (Центр меньшей окружности внутри большей)")

elif math.isclose(distance, sum_radii, rel_tol=1e-9): #Внешнее касание
    print("Окружности имеют внешнее касание")

elif distance > sum_radii: #Окружности лежат одна вне другой
    print("Окружности лежат одна вне другой, не касаясь")