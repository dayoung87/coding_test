_Python 기본 문법 정리_

## 입력
### 띄어쓰기 기준 나누기
```py 
a, b = map(int, input().split())
```

split() 함수 사용

### list로 받기
``` py
inputs = list(map(int, input().split()))
```

list() 함수 사용

### 2중 list로 받기
``` py
arr = [list(map(int,input().split())) for _ in range(N)]
```

### 리스트 기본값 셋팅
``` py
count = [0 for _ in range(10)]
count = [[0]*N for _ in range(N)]
```

10개 요소 0으로 초기화

## 수학
### 절대값
``` py
abs()
```

### 버림
```py
import math

math.floor()
```

### 올림
```py
import math

math.ceil()
```

### 반올림
```py
round()
```

### 진법 변환
```py
bin()   # 10진수 -> 2진수
oct()   # 10진수 -> 8진수
hex()   # 10진수 -> 16진수
```
``` py
format(42, 'b') # 10진수 -> 2진수
format(42, 'o')   # 10진수 -> 8진수
format(42, 'x')   # 10진수 -> 16진수
```

접두어 제외하여 출력

```py
int(k, n)   # n진수 -> 10진수
```

## 문자
### 아스키코드 구하기
``` py
ord()   # 문자 -> 아스키코드
chr()   # 아스키코드 -> 문자
```

### 숫자를 문자로 변환
```py
str(n)
```

## 자료형
### 집합
```py
num = set() # 빈 집합 생성
num = set([1, 2, 2, 3]) # 리스트 -> 집합 변환

```
``` py
num.add(3)  # 원소 하나 추가
num.update([1, 2, 3])   # 원소 N개 추가 

num.remove(3)   # 원소 하나 삭제 (존재하지 않을 경우 KeyError)
num.discard(3)  # 원소 하나 삭제 (존재하지 않아도 오류 발생 안함)

num.clear() # 모든 원소 삭제
```