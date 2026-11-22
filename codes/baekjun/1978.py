# 1978 소수 찾기
"""
1차:
    2부터 시작해서 숫자의 제곱근까지 반복해서 나눔.
    1은 소수가 아님. 
    나머지가 0인 경우가 1번이라도 있다면 소수 아님.

2차:
    시간제한 2초 -> 2*(10^8) 연산 가능
    입력N = 100 = 10^2
"""
N = int(input())
num = list(map(int,input().split()))
cnt = 0

for k in num:
    status = True
    if k == 1:  # 1은 소수가 아님
        status = False
    else:
        for i in range(2, k-1):
            if(k % i == 0):
                status = False
                break
    if status == True:
        cnt += 1

print(cnt)

"""
import math

n = int(input())
cnt = 0

num = list(map(int, input().split()))
for i in num:

    if i == 1:
        continue
    
    else:
        for k in range(2, math.floor(math.sqrt(i))):
            if(i % k == 0):
                continue
            else:
                cnt += 1

print(cnt)
"""