# 2007. 패턴 마디의 길이
"""
    중복 등장한 철자를 기준으로 나누어서 반복되는 단어 자체를 추출해보려 했다.
    하지만 마디의 길이를 찾는데는 그냥 슬라이싱해서 비교하는 게 나은 선택이었던 것 같다.
    나중에 다시 풀어보면 더 좋은 방법이 떠오르려나
"""

T = int(input())

for test_case in range(1, T+1):
    sentence = input()

    for i in range(1, 11):
        word = sentence[:i]
        temp = sentence[i:2*i]

        if word == temp:
            print(f"#{test_case} {i}")
            break