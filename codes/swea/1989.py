# 1989. 초심자의 회문 검사

T = int(input())
for test_case in range(1, T+1):
    word = input()
    n = len(word)
    ans = 1

    for i in range(0, n//2):
        if word[i] != word[n-i-1]:
            ans = 0
    print(f"#{test_case} {ans}")