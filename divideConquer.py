def Power_iterative(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result

def Power(base, exp):
    if exp == 1:
        return base
    if exp == 0:
        return 1


    base2 = Power(base, exp // 2)
    if exp % 2 == 0:
        return base2 * base2
    else:
        return base2 * base2 * base

def Power_fast_iterative(base, exp):
    result = 1
    while exp > 0:
        if exp % 2:
            result *= base
        base *= base
        exp //= 2
    return result

def Fibonacci_recursive(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    return Fibonacci_recursive(n - 1) + Fibonacci_recursive(n - 2)

def matrix_Multiply(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(B)))#numpy버전으로 해볼것
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def matrix_Power(A, n):
    if n > 1:
        A = matrix_Power(A, n // 2)
        A = matrix_Multiply(A, A)
        if n % 2:
            B = [[1, 1], [1, 0]]
            A = matrix_Multiply(A, B)
    return A


def Fibonacci(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n - 1)
    return Y[0][0]

def ThueMorse_iterative(idx):
    
    morse = [0, 1]
    j = 2
    
    while j <= idx: #범위수정
        morse += [1 - x for x in morse]
        j *= 2
    return morse[idx]



def ThueMorse(idx):
    if idx == 0:
        return 0
    if idx == 1:
        return 1
    if idx % 2 == 0:
        return ThueMorse(idx // 2)
    else:
        return 1 - ThueMorse(idx // 2)



if __name__ == "__main__":
    print("9장: 분할 정복")
    arr = [38, 27, 43, 3, 9, 82, 10]
    print("병합 정렬:", merge_sort(arr))
    print("단순 반복 5^12:", Power_iterative(5, 12))
    print("분할 정복 5^12:", Power(5, 12))
    print("빠른 반복 5^12:", Power_fast_iterative(5, 12))
    print("재귀 피보나치 F(10):", Fibonacci_recursive(10))
    print("행렬 피보나치 F(10):", Fibonacci(10))
    print("투에모스 생성:", [ThueMorse_iterative(i) for i in range(16)])
    print("투에모스 재귀:", [ThueMorse(i) for i in range(16)])
