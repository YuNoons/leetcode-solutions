"""
1. 3 points
Difficulty: Easy
https://olymp.hse.ru/mirror/pubs/share/816248825.pdf
"""

# если t = 0 - вывести минимальное количество операций, если t = 1 необходимо также вывести сами операции
t = input()

a, b, c = sorted(list(map(int, input().split())))

sum_num = sum([a, b, c])

if sum_num % 3 != 0:
    print("No")
    exit()
else:
    print("Yes")

merging_numbers = sum_num // 3

if t == "0":
    print(max(abs(a - merging_numbers), abs(b - merging_numbers), abs(c - merging_numbers)))
    exit()


def search_merging_numbers(a, b):
    min_operations = min(merging_numbers - a, b - merging_numbers)
    return a + min_operations, b - min_operations, [f"{a + i} {b - i}" for i in range(min_operations)]

operations = []
while not (a == b == c):
    a, c, min_operation = search_merging_numbers(a, c)
    operations += min_operation
    a, b, c = sorted([a, b, c])


print(len(operations))
print("\n".join(operations))
