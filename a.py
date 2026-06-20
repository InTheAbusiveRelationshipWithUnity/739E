n, ta, tb = map(int, input().split())

a_inp = input().split()
b_inp = input().split()

a = [0.0] + [float(i) for i in a_inp]
b = [0.0] + [float(i) for i in b_inp]

dp = [0.0] * (n + 1)  # максимальное математическое ожидание с учетом штрафов
dpa = [0] * (n + 1)  # сколько покеболов было потрачено для достижения результата dp[i]
dpb = [0] * (n + 1)  # сколько ультраболов было потрачено для достижения результата dp[i].

def compair(w1, w2):
    """
    Ищем оптимум для конкретных штрафов 
    """
    for i in range(1, n + 1):
        """Проходимся по всей дп табличке и обновляем ожидания"""
        dp[i] = dp[i - 1]
        dpa[i] = dpa[i - 1]
        dpb[i] = dpb[i - 1]

        # Испольуем только покебол
        val1 = dp[i - 1] + a[i] - w1
        if val1 > dp[i]:
            dp[i] = val1
            dpa[i] = dpa[i - 1] + 1
            dpb[i] = dpb[i - 1]

        # Используем только ультрабол
        val2 = dp[i - 1] + b[i] - w2
        if val2 > dp[i]:
            dp[i] = val2
            dpa[i] = dpa[i - 1]
            dpb[i] = dpb[i - 1] + 1

        # Херачим оба шара
        val3 = dp[i - 1] + a[i] + b[i] - a[i] * b[i] - w1 - w2
        if val3 > dp[i]:
            dp[i] = val3
            dpa[i] = dpa[i - 1] + 1
            dpb[i] = dpb[i - 1] + 1

eps = 1e-8
left1, right1 = 0.0, 1.0 

while right1 - left1 > eps:
    mid1 = (left1 + right1) / 2 # используем метод половинного деления, только не для нелинейных уравнений
    left2, right2 = 0.0, 1.0

    while right2 - left2 > eps:
        mid2 = (left2 + right2) / 2
        compair(mid1, mid2)
        if dpb[n] > tb:
        # Если мы потратили больше шаров, чем было, то штраф надо поднять, то есть левыю границу сдвинуть ближе
            left2 = mid2
        else:
            right2 = mid2

    compair(mid1, right2)
    if dpa[n] > ta:
        # Если мы потратили больше шаров, чем было, то штраф надо поднять, то есть левыю границу сдвинуть к центру
        left1 = mid1
    else:
        right1 = mid1

compair(right1, right2)
final = dp[-1] + right1 * ta + right2 * tb
print(final)