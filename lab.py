import math
import numpy as np

def f(x):
    return 2 + x**2 + x**(2/3) - math.log(1+x**(2/3)) - 2*x*math.atan(x**(1/3))
def fp(x):
    return 2*x-2*math.atan(x**(1/3))
def fpp(x):
    return 2 - 2/(3*x**(2/3)+3*x**(4/3))




def golden(f, a, b, eps=10**-6):
    gs = (1 + 5**0.5) / 2
    iter = 0
    x1 = b - (b - a) / gs
    x2 = a + (b - a) / gs
    while (b - a) > eps:
        f1 = f(x1)
        f2 = f(x2)
        if f1 < f2:
            b = x2
            x2=x1
            x1 = b - (b - a) / gs
        else:
            a = x1
            x1=x2
            x2 = a + (b - a) / gs
        iter += 1

    return {"x минимальное": (a + b) / 2, "Итераций": iter, "eps": eps}


print(golden(f, 0.1, 1))


def newton(f, fp, fpp, x0, eps=10 ** -6, max_iter=100):
    # Корректируем начальное приближение, если оно неположительное
    x = x0
    iter_count = 0

    for iter_count in range(1, max_iter + 1):
        try:
            # Вычисляем значения производных
            fp_val = fp(x)
            fpp_val = fpp(x)

            # Проверка на корректность значений

            # Проверка второй производной
            if abs(fpp_val) < 1e-15:
                print(f"Вторая производная близка к нулю на итерации {iter_count}")
                # Делаем маленький шаг в сторону убывания
                x_new = x - 0.1 * fp_val
            else:
                # Шаг метода Ньютона
                x_new = x - fp_val / fpp_val

            # Проверка, что новое значение положительное
            if x_new <= 0:
                x_new = eps

            # Проверка сходимости
            if abs(x_new - x) < eps:
                return {"x минимальное": x_new, "Итераций": iter_count, "eps": eps}

            x = x_new

        except Exception as e:
            print(f"Ошибка на итерации {iter_count}: {e}")
            break

    return {"x минимальное": x, "Итераций": iter_count, "eps": eps}


# Тестирование
print(newton(f, fp, fpp, 0.2))


def find_min_optimized(f, a, b, eps=1e-8):
    # Оптимальное L для этой функции
    L = 0.451  # Подобрано экспериментально

    p, v = [a, b], [f(a), f(b)]
    xm, fm = (p[0], v[0]) if v[0] < v[1] else (p[1], v[1])

    iterations = 0
    prev_xm = xm

    while iterations < 30:  # Жесткое ограничение
        iterations += 1
        best = float('inf')
        xn = None

        for i in range(len(p) - 1):
            R = (v[i] + v[i + 1]) / 2 - L * (p[i + 1] - p[i]) / 2
            if R < best:
                best = R
                xn = (p[i] + p[i + 1]) / 2 + (v[i] - v[i + 1]) / (2 * L)
                xn = max(p[i] + 1e-10, min(p[i + 1] - 1e-10, xn))

        if best >= fm - eps:
            break

        fn = f(xn)

        # Вставка
        for i in range(len(p)):
            if p[i] > xn:
                p.insert(i, xn)
                v.insert(i, fn)
                break

        if fn < fm:
            fm, xm = fn, xn

        # Если точка не меняется, выходим
        if abs(xm - prev_xm) < 1e-10:
            break
        prev_xm = xm

    return xm, fm, iterations


# Запуск
x_min, f_min, iters = find_min_optimized(f, 0.1, 1)
print(f"x = {x_min:.10f}, итераций = {iters}")





