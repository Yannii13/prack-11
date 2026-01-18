for n in range(1, 14):
    for k in range(1, 13):
        ost= 365 - 28*n - 30*k
        if ost > 0 and ost % 31 == 0:
            m = ost // 31
            if 1 <= m <= 11:
                print(n, k, m)