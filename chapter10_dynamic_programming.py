"""10장: 동적 계획. 출처: Algorithm-10-DynamicProgramming(1).pdf.

Python 코드는 강의 흐름을 유지하고 의사코드는 Python으로 옮겼습니다.
9장 복습(p.8), 실습 구현, 역추적 보완과 실행부는 주석으로 구분합니다.
외부 패키지가 필요 없습니다. 각 함수의 인덱스 기준을 확인하세요.
"""

# %% 피보나치: p.8의 9장 복습 코드도 포함
def Fibonacci_recursive(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    return Fibonacci_recursive(n - 1) + Fibonacci_recursive(n - 2)


def matrix_Multiply(A, B):
    # p.8에서 생략된 보조 함수. NumPy 대신 Python으로 행렬 곱 계산.
    return [
        [sum(A[i][k] * B[k][j] for k in range(len(B)))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def matrix_Power(A, n):
    # 피보나치 기본 행렬의 n>=1 제곱에 사용하는 강의 구현입니다.
    if n > 1:
        A = matrix_Power(A, n // 2)
        A = matrix_Multiply(A, A)
        if n % 2:
            B = [[1, 1], [1, 0]]
            A = matrix_Multiply(A, B)
    return A


def Fibonacci_matrix(n):
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X, n - 1)
    return Y[0][0]


# %% 피보나치: Bottom-up / Tabulation — p.10
def Fibonacci(n):
    if n <= 1:
        return n
    FT = [0] * (n + 1)
    FT[1] = 1
    for i in range(2, n + 1):
        FT[i] = FT[i - 1] + FT[i - 2]
    return FT[n]


# %% 피보나치: Top-down / Memoization — p.12~13
def fibonacci(n, memo):
    if n <= 1:
        return n
    if memo[n] != -1:
        return memo[n]
    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


# %% 최소 비용 행렬 경로: 재귀 — p.23 의사코드를 Python으로 변환
def matrixPath_recursive(data, i, j):
    # i, j는 Python 리스트처럼 0부터 시작하는 도착 칸의 행/열입니다.
    if i == 0 and j == 0:
        return data[i][j]
    elif i == 0:
        return matrixPath_recursive(data, 0, j - 1) + data[i][j]
    elif j == 0:
        return matrixPath_recursive(data, i - 1, 0) + data[i][j]
    else:
        return min(matrixPath_recursive(data, i - 1, j),
                   matrixPath_recursive(data, i, j - 1)) + data[i][j]


# %% 최소 비용 행렬 경로: DP — p.26~29 의사코드를 Python으로 변환
def matrixPath(data):
    rows, cols = len(data), len(data[0])
    c = [[0] * cols for _ in range(rows)]
    c[0][0] = data[0][0]
    for i in range(1, rows):
        c[i][0] = data[i][0] + c[i - 1][0]
    for j in range(1, cols):
        c[0][j] = data[0][j] + c[0][j - 1]
    for i in range(1, rows):
        for j in range(1, cols):
            c[i][j] = data[i][j] + min(c[i - 1][j], c[i][j - 1])
    # 강의의 최소 비용 외에, 학습용으로 완성된 테이블도 반환합니다.
    return c[-1][-1], c


# %% LCS: 재귀 — p.33 의사코드를 Python으로 변환
def LCS_recursive(X, Y, m, n):
    if m == 0 or n == 0:
        return 0
    elif X[m - 1] == Y[n - 1]:
        return LCS_recursive(X, Y, m - 1, n - 1) + 1
    else:
        return max(LCS_recursive(X, Y, m - 1, n),
                   LCS_recursive(X, Y, m, n - 1))


# %% LCS: 테이블 작성 — p.35~42, Python 구현은 p.42 기준
def LCS_table(X, Y):
    m = len(X)
    n = len(Y)
    dp = [[None] * (n + 1) for i in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 or j == 0:
                dp[i][j] = 0
            elif X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp


def LCS(X, Y):
    # p.42 원문처럼 최장 공통 부분순서의 길이를 반환합니다.
    dp = LCS_table(X, Y)
    return dp[len(X)][len(Y)]


# %% LCS: 문자열 역추적 — p.45 코드를 독립 함수로 완성
def LCS_string(X, Y):
    m, n = len(X), len(Y)
    dp = LCS_table(X, Y)
    index = dp[m][n]
    lcs = [""] * (index + 1)
    lcs[index] = ""
    i, j = m, n
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs[index - 1] = X[i - 1]
            i -= 1
            j -= 1
            index -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    # p.45 코드 기준: 동률이면 왼쪽 이동. p.47 설명은 위쪽 이동입니다.
    # 서로 다른 LCS가 나올 수 있으나 길이가 같으면 모두 정답입니다.
    return "".join(lcs)


# %% 행렬 곱셈 순서: 재귀 — p.53 의사코드를 Python으로 변환
def rMatrixChain(p, i, j):
    # A_i의 크기 = p[i-1] x p[i]. 행렬 번호 i, j는 1부터 시작합니다.
    if i == j:
        return 0
    minimum = float("inf")
    for k in range(i, j):
        q = (rMatrixChain(p, i, k) + rMatrixChain(p, k + 1, j)
             + p[i - 1] * p[k] * p[j])
        if q < minimum:
            minimum = q
    return minimum


# %% 행렬 곱셈 순서: DP — p.54 의사코드를 Python으로 변환
def matrixChain(p):
    n = len(p) - 1
    m = [[0] * (n + 1) for _ in range(n + 1)]
    # 보완: 최적 괄호를 복원하려고 분할 위치 s도 저장합니다.
    s = [[0] * (n + 1) for _ in range(n + 1)]
    for r in range(1, n):
        for i in range(1, n - r + 1):
            j = i + r
            m[i][j] = float("inf")
            for k in range(i, j):
                q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]
                if q < m[i][j]:
                    m[i][j] = q
                    s[i][j] = k
    return m[1][n], m, s


def optimal_parentheses(s, i, j):
    # 추가한 역추적 함수. 예: ((A1 x A2) x A3)
    if i == j:
        return f"A{i}"
    k = s[i][j]
    return (f"({optimal_parentheses(s, i, k)} x "
            f"{optimal_parentheses(s, k + 1, j)})")


# %% 2차원 누적 합 — p.63의 코드를 함수로 정리
def prefix_sum_2d(data):
    rows, cols = len(data), len(data[0])
    dp = [[0] * (cols + 1) for i in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            dp[i][j] = (dp[i][j - 1] + dp[i - 1][j] - dp[i - 1][j - 1]
                        + data[i - 1][j - 1])
    return dp


# %% 2차원 구간 합 — p.66
def range_sum_2d(dp, x1, y1, x2, y2):
    # 좌표는 강의처럼 1부터 시작하며 두 끝점을 포함합니다.
    result = (dp[x2][y2] - dp[x2][y1 - 1]
              - dp[x1 - 1][y2] + dp[x1 - 1][y1 - 1])
    return result


def run_prefix_sum_input():
    # p.63·66의 입력 코드를 연결. m개의 질의를 처리하도록 반복문 보완.
    import sys
    input = sys.stdin.readline
    n, m = map(int, input().split())
    data = []
    for i in range(n):
        a = list(map(int, input().split()))
        data.append(a)
    dp = prefix_sum_2d(data)
    for _ in range(m):
        x1, y1, x2, y2 = map(int, input().split())
        print(range_sum_2d(dp, x1, y1, x2, y2))


# %% 실행 예제 — 추가한 실행부
if __name__ == "__main__":
    import sys
    if "--prefix-input" in sys.argv:
        run_prefix_sum_input()
    else:
        print("10장: 동적 계획")
        memo = [0, 1] + [-1] * 100
        print("피보나치 재귀/행렬/DP/메모:", Fibonacci_recursive(6),
              Fibonacci_matrix(6), Fibonacci(6), fibonacci(6, memo))
        data = [[6, 7, 12, 5], [5, 3, 11, 18],
                [7, 17, 3, 3], [8, 10, 14, 9]]
        cost, table = matrixPath(data)
        print("최소 경로 비용(재귀/DP):", matrixPath_recursive(data, 3, 3), cost)
        for row in table:
            print(row)
        X, Y = "GOOD MORNING.", "GUTEN MORGEN."
        print("LCS 길이:", LCS(X, Y))
        print("LCS 문자열:", repr(LCS_string(X, Y)))
        print("LCS 재귀(작은 예제):", LCS_recursive("ABC", "AC", 3, 2))
        p = [4, 5, 9, 8, 10, 100, 5]
        minimum, m, s = matrixChain(p)
        print("최소 행렬 곱셈 횟수(재귀/DP):", rMatrixChain(p, 1, 6), minimum)
        print("최적 괄호:", optimal_parentheses(s, 1, 6))
        for i in range(1, len(p)):
            print([m[i][j] if j >= i else "-" for j in range(1, len(p))])
        data = [[1, 4, 5, 10, 3], [2, 8, 9, 9, 5], [1, 3, 4, 9, 0],
                [2, 7, 6, 2, 0], [3, 4, 5, 8, 11]]
        dp = prefix_sum_2d(data)
        print("구간 합 (3, 2)~(4, 4):", range_sum_2d(dp, 3, 2, 4, 4))
