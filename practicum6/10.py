print("\n=== Прямоугольник 1 ===")
print("Введите координаты ЛЕВОЙ ВЕРХНЕЙ вершины:")
x1_left = float(input("  x: "))
y1_top = float(input("  y: "))
print("Введите координаты ПРАВОЙ НИЖНЕЙ вершины:")
x1_right = float(input("  x: "))
y1_bottom = float(input("  y: "))

print("\n=== Прямоугольник 2 ===")
print("Введите координаты ЛЕВОЙ ВЕРХНЕЙ вершины:")
x2_left = float(input("  x: "))
y2_top = float(input("  y: "))
print("Введите координаты ПРАВОЙ НИЖНЕЙ вершины:")
x2_right = float(input("  x: "))
y2_bottom = float(input("  y: "))

# Корректировка координат (левая < правая, нижняя < верхняя)
# Для первого прямоугольника
if x1_left > x1_right:
    x1_left, x1_right = x1_right, x1_left
if y1_bottom > y1_top:
    y1_bottom, y1_top = y1_top, y1_bottom

# Для второго прямоугольника
if x2_left > x2_right:
    x2_left, x2_right = x2_right, x2_left
if y2_bottom > y2_top:
    y2_bottom, y2_top = y2_top, y2_bottom

if (abs(x1_left - x2_left) < 0.001 and abs(x1_right - x2_right) < 0.001 and
        abs(y1_top - y2_top) < 0.001 and abs(y1_bottom - y2_bottom) < 0.001):
    print("\nРезультат: Прямоугольники СОВПАДАЮТ")
else:
    #первый внутри второго
    first_inside_second = (x1_left >= x2_left and x1_right <= x2_right and
                           y1_bottom >= y2_bottom and y1_top <= y2_top)

    #второй внутри первого
    second_inside_first = (x2_left >= x1_left and x2_right <= x1_right and
                           y2_bottom >= y1_bottom and y2_top <= y1_top)

    #проверка на пересечение по осям
    intersect_x = not (x1_right < x2_left or x2_right < x1_left)
    intersect_y = not (y1_top < y2_bottom or y2_top < y1_bottom)

    #проверка на касание
    touch_left = abs(x1_right - x2_left) < 0.001
    touch_right = abs(x1_left - x2_right) < 0.001
    touch_top = abs(y1_bottom - y2_top) < 0.001
    touch_bottom = abs(y1_top - y2_bottom) < 0.001

    # Перекрытие по Y при касании по X
    y_overlap_for_touch = (y1_bottom <= y2_top and y1_top >= y2_bottom) or \
                          (y2_bottom <= y1_top and y2_top >= y1_bottom)

    # Перекрытие по X при касании по Y
    x_overlap_for_touch = (x1_left <= x2_right and x1_right >= x2_left) or \
                          (x2_left <= x1_right and x2_right >= x1_left)

    # Проверка разных случаев
    print("\nРезультат анализа:", end=" ")

    if first_inside_second or second_inside_first:
        # Проверка на касание при внутреннем расположении
        touches = False

        # Проверяем все стороны на касание
        if first_inside_second:
            if abs(x1_left - x2_left) < 0.001 or abs(x1_right - x2_right) < 0.001:
                touches = True
            if abs(y1_top - y2_top) < 0.001 or abs(y1_bottom - y2_bottom) < 0.001:
                touches = True
        else:  # second_inside_first
            if abs(x2_left - x1_left) < 0.001 or abs(x2_right - x1_right) < 0.001:
                touches = True
            if abs(y2_top - y1_top) < 0.001 or abs(y2_bottom - y1_bottom) < 0.001:
                touches = True

        if touches:
            print("Прямоугольники имеют касание (один внутри другого)")
        else:
            print("Один прямоугольник лежит внутри другого, не касаясь")

    elif intersect_x and intersect_y:
        # Есть пересечение по обеим осям - прямоугольники пересекаются
        print("Прямоугольники имеют пересечение")

    elif (touch_left and y_overlap_for_touch) or (touch_right and y_overlap_for_touch) or \
            (touch_top and x_overlap_for_touch) or (touch_bottom and x_overlap_for_touch):
        # Касание сторон
        print("Прямоугольники имеют касание")

    else:
        # Не пересекаются и не касаются
        print("Прямоугольники лежат вне друг друга, не касаясь")