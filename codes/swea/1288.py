# 1288. 새로운 불면증 치료법
"""
    파이썬에는 집합이라는 게 존재한다.
    중복없이 판단이 필요할 때는 유용히 사용할것.
    리스트를 이용하려니 이것저것 꼬이고 코드도 복잡해졌다.
"""


T = int(input())

for test_case in range(1, T+1):
    N = int(input())

    num = set()
    c = 0

    while(len(num) < 10):
        c += 1
        temp = str(c*N)

        for digit in temp:
            num.add(digit)

    print(f"#{test_case} {c*N}")


"""
T = int(input())

for test_case in range(1, T+1):
    N = int(input())
    arr = [0 for _ in range(10)]
    c = 0
    total = 0

    while(total != 10):
        total = 0
        c += 1
        temp = c*N
        while(temp >= 10):
            arr[temp%10] = 1
            temp //= 10
        arr[temp] = 1

        for k in arr:
            total += k

    print(f"#{test_case} {c*N}")
"""