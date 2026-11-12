# 2071 평균값 구하기 
"""
    반올림을 구하는 법을 까먹어서 int(sum/10)로 감쌌더니 올림이 됨
    반올림은 round() 기억합시다...^^
"""

T = int(input())

for test_case in range(T):
    num = list(map(int, input().split()))
    sum = 0
    for i in num:
        sum += i
    print(f"#{test_case} {round(sum/10)}")