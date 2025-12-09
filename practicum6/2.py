size_hole = input()
x_hole, y_hole = map(int, size_hole.split('x'))
size_brick = input()
x_brick, y_brick, z_brick = map(int, size_brick.split('x'))
if x_brick <= x_hole and y_brick <= y_hole:
    print('да')
elif y_brick <= x_hole and x_brick <= y_hole:
    print('да')
elif y_brick <= x_hole and z_brick <= y_hole:
    print('да')
elif z_brick <= x_hole and y_brick <= y_hole:
    print('да')
elif x_brick <= x_hole and z_brick <= y_hole:
    print('да')
elif z_brick <= x_hole and x_brick <= y_hole:
    print('да')
else:
    print('нет')