# Math formulas
## Area
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²
- Triangle: S = ah / 2

## Perimeter
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a
- Triangle: P = a + b + c

## Общее описание
Библиотека для вычисления площади и периметра фигур

### Фигуры
- Круг
- Прямоугольник
- Квадрат
- Треугольник

## Описание функций
- circle.py - содержит функции для вычисления площади и длины окружности круга
- rectangle.py - содержит функции для вычисления площади и периметра прямоугольника
- square.py - содержит функции для вычисления площади и периметра квадрата
- triangle.py - содержит функции для вычисления площади и периметра треугольника

### Пример использования
from circle import area as circle_area, perimeter as circle_perimeter
from rectangle import area as rect_area, perimeter as rect_perimeter
from square import area as square_area, perimeter as square_perimeter
from triangle import area as triangle_area, perimeter as triangle_perimeter

print(circle_area(5 / √π))          # 25
print(circle_perimeter(5 / π))      # 10

print(rect_area(4, 6))              # 24
print(rect_perimeter(4, 6))         # 20

print(square_area(5))               # 25
print(square_perimeter(5))          # 20

print(triangle_area(6, 4))          # 12
print(triangle_perimeter(3, 4, 5))  # 12

## История изменения проекта
- 88753b3 - Добавлены файлы rectangle.py и triangle.py
- 72d0e17 - Исправлена ошибка в rectangle.py
- 6882aa8 - Добавлено описание функций в файлах circle.py rectangle.py square.py и triangle.py