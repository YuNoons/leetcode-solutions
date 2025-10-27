"""
1. RoomDoor
Difficulty: Easy
Topics: Array, Hash Table
https://leetcode.com/problems/two-sum/description/
"""

X, Y, Z = map(int, input().split())
S1, C1, S2, C2 = map(int, input().split())
A, B = map(int, input().split())

# Если дверь не помещается по высоте — невозможно
if B > Z:
    print(-1)
    exit()

max_wall = max(X, Y) * Z * 2   # Площадь макс. стены
min_wall = min(X, Y) * Z * 2  # Площадь мин. стены
S_door = A * B

def calc():    
    # Все стены в обоях 1
    if S1 >= max_wall + min_wall - S_door:
        area1 = C1 * (max_wall + min_wall - S_door)
    else:
        area1 = float('inf')

    # Все стены в обоях 2
    if S2 >= max_wall + min_wall - S_door:
        area2 = C2 * (max_wall + min_wall - S_door)
    else:
        area2 = float('inf')

    # Дверь в стене XY
    if X >= A:
        # Стены XZ в обоях 1, а стены YZ в обоях 2
        area_xy1 = C1 * (2 * X * Z - S_door) + C2 * (Y * Z * 2) if 2 * X * Z - S_door <= S1 and 2 * Y * Z <= S2 else float('inf')
        # Стены XZ в обоях 2, а стены YZ в обоях 1
        area_xy2 = C2 * (2 * X * Z - S_door) + C1 * (Y * Z * 2) if 2 * X * Z - S_door <= S2 and 2 * Y * Z <= S1 else float('inf')
    else:
        area_xy1, area_xy2 = float('inf'), float('inf')

    area3 = min(area_xy1, area_xy2) 

    # Дверь в стене YZ
    if Y >= A:
        # Стены XZ в обоях 1, а стены YZ в обоях 2
        area_yz1 = C1 * (2 * X * Z) + C2 * (Y * Z * 2 - S_door) if 2 * X * Z <= S1 and 2 * Y * Z - S_door <= S2 else float('inf')
        # Стены XZ в обоях 2, а стены YZ в обоях 1
        area_yz2 = C2 * (2 * X * Z) + C1 * (Y * Z * 2 - S_door) if 2 * X * Z <= S2 and 2 * Y * Z - S_door <= S1 else float('inf')
    else:
        area_yz1, area_yz2 = float('inf'), float('inf')

    area4 = min(area_yz1, area_yz2)

    min_area = min(area1, area2, area3, area4)
    min_area = float('inf')

    return min_area if min_area != float('inf') else -1 
        

print(calc())
