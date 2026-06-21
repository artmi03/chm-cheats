"""
chm_cheats — шпаргалка для экзамена по численным методам.

Использование:
    import chm_cheats as chm
    print(chm.get('bisection'))     # выводит готовый код метода
    chm.list_methods()              # показывает список всех доступных тем

ВАЖНО: эта библиотека НЕ предназначена для импорта в финальный
экзаменационный ноутбук! Используй её только как соседнее окно/терминал
для подсказки, а сам код вручную копируй в свой рабочий файл —
так в сдаваемой работе останутся только разрешённые preподавателем
методы (numpy/scipy/matplotlib), без посторонних импортов.
"""

_METHODS = {}


def _register(name, code):
    _METHODS[name] = code.strip("\n")


def get(name):
    """Возвращает готовый код метода как строку для копирования."""
    if name not in _METHODS:
        close = [k for k in _METHODS if name.lower() in k.lower()]
        hint = f" Возможно, вы имели в виду: {close}" if close else ""
        raise KeyError(f"Метод '{name}' не найден.{hint} Используйте list_methods().")
    return _METHODS[name]


def show(name):
    """Печатает код метода в консоль (удобно в Jupyter/Colab)."""
    print(get(name))


def list_methods():
    """Печатает список всех доступных методов."""
    for key in sorted(_METHODS):
        print(key)


# ============================================================
# 1. БИСЕКЦИЯ
# ============================================================
_register("bisection", '''
def bisection(f, a, b, eps=1e-6, max_iter=1000):
    """Метод половинного деления для f(x) = 0 на [a, b]."""
    if f(a) * f(b) > 0:
        raise ValueError("знаки f(a) и f(b) должны быть разными")

    for i in range(max_iter):
        c = (a + b) / 2

        if abs(f(c)) < eps or (b - a) / 2 < eps:
            return c, i

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    return c, max_iter


# пример использования:
# f = lambda x: x**3 - 2*x - 5
# root, iters = bisection(f, 1, 3)
''')


# ============================================================
# 2. МЕТОД ФУНКЦИОНАЛЬНОЙ (ПРОСТОЙ) ИТЕРАЦИИ
# ============================================================
_register("fixed_point_iteration", '''
def fixed_point_iteration(phi, x0, eps=1e-6, max_iter=1000):
    """Метод простой итерации: x = phi(x).
    Требует |phi'(x)| < 1 в окрестности корня (иначе не сойдётся)."""
    x_old = x0

    for i in range(max_iter):
        x_new = phi(x_old)

        if abs(x_new - x_old) < eps:
            return x_new, i

        x_old = x_new

    return x_new, max_iter


# пример использования:
# f(x) = x^2 - x - 2 = 0  ->  x = phi(x) = sqrt(x + 2)
# phi = lambda x: (x + 2) ** 0.5
# root, iters = fixed_point_iteration(phi, x0=1.5)
''')


# ============================================================
# 3. МЕТОД НЬЮТОНА (КАСАТЕЛЬНЫХ)
# ============================================================
_register("newton", '''
def newton(f, f_prime, x0, eps=1e-6, max_iter=1000):
    """Метод Ньютона: x_{n+1} = x_n - f(x_n)/f'(x_n)."""
    x_old = x0

    for i in range(max_iter):
        x_new = x_old - f(x_old) / f_prime(x_old)

        if abs(x_new - x_old) < eps:
            return x_new, i

        x_old = x_new

    return x_new, max_iter


# пример использования:
# f = lambda x: x**3 - 2*x - 5
# f_prime = lambda x: 3*x**2 - 2
# root, iters = newton(f, f_prime, x0=2)

# если производная не дана аналитически, численная (центральная разность):
# f_prime = lambda x, h=1e-6: (f(x+h) - f(x-h)) / (2*h)
''')


# ============================================================
# 4. МОДИФИЦИРОВАННЫЙ МЕТОД НЬЮТОНА (фикс. производная)
# ============================================================
_register("newton_modified", '''
def newton_modified(f, f_prime_fixed, x0, eps=1e-6, max_iter=1000):
    """Модифицированный метод Ньютона — производная вычисляется
    ОДИН РАЗ в начальной точке и не пересчитывается на каждом шаге.
    Дешевле по вычислениям, но сходится медленнее (линейно)."""
    df0 = f_prime_fixed(x0)   # производная вычисляется один раз!
    x_old = x0

    for i in range(max_iter):
        x_new = x_old - f(x_old) / df0   # используем ту же df0 всегда

        if abs(x_new - x_old) < eps:
            return x_new, i

        x_old = x_new

    return x_new, max_iter


# пример использования:
# f = lambda x: np.exp(x) - x - 2
# f_prime = lambda x: np.exp(x) - 1
# root, iters = newton_modified(f, f_prime, x0=1)
''')


# ============================================================
# 5. МЕТОД ХОРД (СЕКУЩИХ)
# ============================================================
_register("chord_method", '''
def chord_method(f, a, b, eps=1e-6, max_iter=1000):
    """Метод хорд: заменяет f(x) прямой через (a,f(a)) и (b,f(b)),
    берёт точку пересечения прямой с осью x как новое приближение."""
    if f(a) * f(b) > 0:
        raise ValueError("знаки f(a) и f(b) должны быть разными")

    for i in range(max_iter):
        c = a - f(a) * (b - a) / (f(b) - f(a))

        if abs(f(c)) < eps or abs(b - a) < eps:
            return c, i

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    return c, max_iter


# пример использования:
# f = lambda x: x**3 - 2*x - 5
# root, iters = chord_method(f, 1, 3)
''')
