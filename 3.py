MAX_VAL = 150
fifth_powers = [i ** 5 for i in range(MAX_VAL + 1)]
power_to_num = {fifth_powers[i]: i for i in range(1, MAX_VAL + 1)}
for a in range(1, MAX_VAL + 1):
    a5 = fifth_powers[a]
    for b in range(a, MAX_VAL + 1):
        b5 = fifth_powers[b]
        sum_ab = a5 + b5
        for c in range(b, MAX_VAL + 1):
            c5 = fifth_powers[c]
            sum_abc = sum_ab + c5
            for d in range(c, MAX_VAL + 1):
                d5 = fifth_powers[d]
                total = sum_abc + d5
                if total in power_to_num:
                    e = power_to_num[total]
                    if e > d:
                        result = a + b + c + d + e
                        print(f"Решение: {a}⁵ + {b}⁵ + {c}⁵ + {d}⁵ = {e}⁵")
                        print(f"Сумма a+b+c+d+e = {result}")
                        exit()
print("Решение не найдено в заданном диапазоне.")