# 2941. 크로아티아 알파벳
"""
    풀이는 맞았으나 더 python스러운 풀이방법을 생각해보자
    1. in을 사용하여 조건문 간소화
    2. replace()를 사용하여 코드 간소화
"""





"""
word = input()
ans = 0

for i in range(len(word)):
    if word[i] == "=":
        if word[i-1] == "c" or word[i-1] == "s":
            ans -= 1
        elif word[i-1] == "z":
            if i >= 2 and word[i-2] == "d":
                ans -= 2
            else:
                ans -= 1

    elif word[i] == "-":
        if word[i-1] == "c" or word[i-1] == "d":
            ans -= 1

    elif word[i] == "j":
        if word[i-1] == "l" or word[i-1] == "n":
            ans -= 1

    ans += 1

print(ans)
"""
