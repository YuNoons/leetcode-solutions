"""
1. Search bouquets
Difficulty: Easy
https://olymp.hse.ru/mirror/pubs/share/898285657.pdf
"""

# количество различных типов цветов и количество запросов.
number_types_flowers, number_requests = map(int, input().split())

# имеющиеся цветы
flowers_available = sorted(list(map(int, input().split())))

# запросы Пети
requests = list(map(int, input().split()))

list_num_bouquets = []  # список хранения кол-во букетов 
min_flowers_available = min(flowers_available)     # минимальное кол-во имеющихся цветов
max_flowers_available = max(flowers_available)     # максимальное кол-во имеющихся цветов

dict_result = {}    # проверенные готовые результаты

# ищем префиксную сумму списка flowers_available
n = len(flowers_available)
pref_sum = [0] * (n + 1)
for i in range(n):
    pref_sum[i + 1] = pref_sum[i] + flowers_available[i]


def money_check(request, k):
    left_index, right_index = 0, n
    while left_index != right_index:
        s = (left_index + right_index) // 2
        if flowers_available[s] < k:
            left_index = s + 1
        else:
            right_index = s
    return (left_index) * k - pref_sum[left_index] <= request


def search_num_bouquets(request, min_floor, max_floor):
    while min_floor != max_floor:
        k = (max_floor + min_floor) // 2    # среднее число букетов
        if money_check(request, k):
            min_floor = k + 1
        else:
            max_floor =  k
    return min_floor - 1


for request in requests:
    max_flowers = max_flowers_available + request // number_types_flowers + 1

    if request in dict_result:
        list_num_bouquets.append(dict_result[request])
    else:
        result = search_num_bouquets(request, min_flowers_available, max_flowers)
        list_num_bouquets.append(result)
        dict_result[request] = result

print(*list_num_bouquets)
