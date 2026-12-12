import math


class Geometry:
    """Класс с математическими формулами из курса геометрии.
    Все методы статические — можно вызывать как Geometry.area_circle(r).
    При некорректных входных данных возбуждается ValueError.
    """

    # =====================================================================
    # Вспомогательные проверки
    # =====================================================================
    @staticmethod
    def _positive(*values):
        if any(v <= 0 for v in values):
            raise ValueError("Все параметры должны быть положительными")

    @staticmethod
    def _non_negative(*values):
        if any(v < 0 for v in values):
            raise ValueError("Все параметры должны быть неотрицательными")

    # =====================================================================
    # Планиметрия: треугольник
    # =====================================================================
    @staticmethod
    def triangle_perimeter(a, b, c):
        """Периметр треугольника по трём сторонам."""
        Geometry._positive(a, b, c)
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Нарушено неравенство треугольника")
        return a + b + c

    @staticmethod
    def triangle_area_heron(a, b, c):
        """Площадь треугольника по формуле Герона."""
        p = Geometry.triangle_perimeter(a, b, c) / 2
        return math.sqrt(p * (p - a) * (p - b) * (p - c))

    @staticmethod
    def triangle_area_base_height(a, h):
        """Площадь треугольника через основание и высоту: S = ½·a·h."""
        Geometry._positive(a, h)
        return 0.5 * a * h

    @staticmethod
    def triangle_area_sas(a, b, angle_deg):
        """Площадь треугольника по двум сторонам и углу между ними: S = ½·a·b·sinγ."""
        Geometry._positive(a, b)
        return 0.5 * a * b * math.sin(math.radians(angle_deg))

    # =====================================================================
    # Прямоугольник, квадрат, параллелограмм, ромб, трапеция
    # =====================================================================
    @staticmethod
    def rectangle_area(a, b):
        """Площадь прямоугольника."""
        Geometry._positive(a, b)
        return a * b

    @staticmethod
    def rectangle_perimeter(a, b):
        """Периметр прямоугольника."""
        Geometry._positive(a, b)
        return 2 * (a + b)

    @staticmethod
    def rectangle_diagonal(a, b):
        """Диагональ прямоугольника (теорема Пифагора)."""
        Geometry._positive(a, b)
        return math.hypot(a, b)

    @staticmethod
    def square_area(a):
        """Площадь квадрата."""
        Geometry._positive(a)
        return a * a

    @staticmethod
    def square_perimeter(a):
        """Периметр квадрата."""
        Geometry._positive(a)
        return 4 * a

    @staticmethod
    def square_diagonal(a):
        """Диагональ квадрата: d = a√2."""
        Geometry._positive(a)
        return a * math.sqrt(2)

    @staticmethod
    def parallelogram_area(a, h):
        """Площадь параллелограмма через сторону и высоту: S = a·h."""
        Geometry._positive(a, h)
        return a * h

    @staticmethod
    def parallelogram_area_sas(a, b, angle_deg):
        """Площадь параллелограмма через две стороны и угол: S = a·b·sinα."""
        Geometry._positive(a, b)
        return a * b * math.sin(math.radians(angle_deg))

    @staticmethod
    def rhombus_area_diagonals(d1, d2):
        """Площадь ромба через диагонали: S = ½·d1·d2."""
        Geometry._positive(d1, d2)
        return 0.5 * d1 * d2

    @staticmethod
    def trapezoid_area(a, b, h):
        """Площадь трапеции: S = ((a+b)/2)·h."""
        Geometry._positive(a, b, h)
        return 0.5 * (a + b) * h

    @staticmethod
    def trapezoid_midline(a, b):
        """Средняя линия трапеции."""
        Geometry._positive(a, b)
        return 0.5 * (a + b)

    # =====================================================================
    # Окружность и круг
    # =====================================================================
    @staticmethod
    def circle_circumference(r):
        """Длина окружности: C = 2πr."""
        Geometry._positive(r)
        return 2 * math.pi * r

    @staticmethod
    def circle_area(r):
        """Площадь круга: S = πr²."""
        Geometry._positive(r)
        return math.pi * r * r

    @staticmethod
    def sector_area(r, angle_deg):
        """Площадь кругового сектора с углом в градусах."""
        Geometry._positive(r)
        return 0.5 * r * r * math.radians(angle_deg)

    @staticmethod
    def arc_length(r, angle_deg):
        """Длина дуги окружности с углом в градусах."""
        Geometry._positive(r)
        return r * math.radians(angle_deg)

    # =====================================================================
    # Правильный многоугольник
    # =====================================================================
    @staticmethod
    def regular_polygon_perimeter(n, a):
        """Периметр правильного n-угольника со стороной a."""
        if n < 3:
            raise ValueError("n должно быть ≥ 3")
        Geometry._positive(a)
        return n * a

    @staticmethod
    def regular_polygon_area(n, a):
        """Площадь правильного n-угольника."""
        if n < 3:
            raise ValueError("n должно быть ≥ 3")
        Geometry._positive(a)
        return 0.25 * n * a * a / math.tan(math.pi / n)

    # =====================================================================
    # Тригонометрия и теоремы
    # =====================================================================
    @staticmethod
    def pythagorean_hypotenuse(a, b):
        """Гипотенуза по теореме Пифагора."""
        Geometry._positive(a, b)
        return math.hypot(a, b)

    @staticmethod
    def pythagorean_leg(c, a):
        """Катет по теореме Пифагора, если известны гипотенуза и другой катет."""
        Geometry._positive(a, c)
        if c <= a:
            raise ValueError("Гипотенуза должна быть больше катета")
        return math.sqrt(c * c - a * a)

    @staticmethod
    def law_of_cosines(a, b, angle_deg):
        """Третья сторона треугольника по теореме косинусов."""
        Geometry._positive(a, b)
        return math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(angle_deg)))

    @staticmethod
    def law_of_sines_side(a, angle_a_deg, angle_b_deg):
        """Сторона b по теореме синусов: a/sinA = b/sinB."""
        if not (0 < angle_a_deg < 180 and 0 < angle_b_deg < 180):
            raise ValueError("Углы должны быть в диапазоне (0, 180)")
        Geometry._positive(a)
        return a * math.sin(math.radians(angle_b_deg)) / math.sin(math.radians(angle_a_deg))

    # =====================================================================
    # Аналитическая геометрия на плоскости
    # =====================================================================
    @staticmethod
    def distance(x1, y1, x2, y2):
        """Расстояние между двумя точками."""
        return math.hypot(x2 - x1, y2 - y1)

    @staticmethod
    def midpoint(x1, y1, x2, y2):
        """Середина отрезка."""
        return ((x1 + x2) / 2, (y1 + y2) / 2)

    # =====================================================================
    # Стереометрия
    # =====================================================================
    @staticmethod
    def cube_volume(a):
        """Объём куба."""
        Geometry._positive(a)
        return a ** 3

    @staticmethod
    def cube_surface(a):
        """Площадь поверхности куба: S = 6a²."""
        Geometry._positive(a)
        return 6 * a * a

    @staticmethod
    def parallelepiped_volume(a, b, c):
        """Объём прямоугольного параллелепипеда."""
        Geometry._positive(a, b, c)
        return a * b * c

    @staticmethod
    def parallelepiped_surface(a, b, c):
        """Площадь поверхности параллелепипеда: S = 2(ab+bc+ac)."""
        Geometry._positive(a, b, c)
        return 2 * (a * b + b * c + a * c)

    @staticmethod
    def prism_volume(base_area, h):
        """Объём призмы: V = S_осн · h."""
        Geometry._positive(base_area, h)
        return base_area * h

    @staticmethod
    def pyramid_volume(base_area, h):
        """Объём пирамиды: V = ⅓·S_осн·h."""
        Geometry._positive(base_area, h)
        return base_area * h / 3

    @staticmethod
    def cylinder_volume(r, h):
        """Объём цилиндра: V = πr²h."""
        Geometry._positive(r, h)
        return math.pi * r * r * h

    @staticmethod
    def cylinder_surface(r, h):
        """Полная площадь поверхности цилиндра: 2πr(r + h)."""
        Geometry._positive(r, h)
        return 2 * math.pi * r * (r + h)

    @staticmethod
    def cone_volume(r, h):
        """Объём конуса: V = ⅓πr²h."""
        Geometry._positive(r, h)
        return math.pi * r * r * h / 3

    @staticmethod
    def cone_surface(r, h):
        """Полная площадь поверхности конуса (с образующей по Пифагору)."""
        Geometry._positive(r, h)
        l = math.hypot(r, h)
        return math.pi * r * (r + l)

    @staticmethod
    def sphere_volume(r):
        """Объём шара: V = (4/3)πr³."""
        Geometry._positive(r)
        return 4 / 3 * math.pi * r ** 3

    @staticmethod
    def sphere_surface(r):
        """Площадь поверхности сферы: S = 4πr²."""
        Geometry._positive(r)
        return 4 * math.pi * r * r

    @staticmethod
    def sphere_from_volume(volume):
        """Радиус шара по объёму."""
        Geometry._positive(volume)
        return (3 * volume / (4 * math.pi)) ** (1 / 3)
