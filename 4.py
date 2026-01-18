n = int(input('Введите натуральное число:'))
count_3 = 0  # количество цифр 3
last_digit = n % 10
count_last = 0  #последняя цифра
count_even = 0
sum_5 = 0  # сумма цифр больше пяти
product_7 = 1
count_0_5 = 0
temp = n

while temp > 0:
    digit = temp % 10
    if digit == 3:
        count_3 += 1
    if digit == last_digit:
        count_last += 1
    if digit % 2 == 0:
        count_even += 1
    if digit > 5:
        sum_5 += digit
    if digit > 7:
        product_7 *= digit
    if digit == 0 or digit == 5:
        count_0_5 += 1
    temp //= 10
if n == 0:
    count_last = 1  # последняя цифра 0 встречается 1 раз
    count_even = 1  # 0 - четное число
    count_0_5 = 1  # 0 входит в цифры 0 и 5
print(count_3)
print(count_last)
print(count_even)
print(sum_5)
print(product_7)
print(count_0_5)