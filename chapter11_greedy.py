
def greedy_change(amount, denominations):
    counts = {}
    for coin in sorted(denominations, reverse=True):
        count = amount // coin
        if count:
            counts[coin] = count
        amount %= coin
 
    return counts, amount



def minimum_coins(amount, coins=(2, 5)):
    
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for n in range(1, amount + 1):
        for coin in coins:
            if n >= coin:
                dp[n] = min(dp[n], dp[n - coin] + 1)
    table = [-1 if value == float("inf") else value for value in dp]
    return table[amount], table


def fractional_knapsack(weights, benefits, capacity):
    order = sorted(range(len(weights)),
                   key=lambda i: benefits[i] / weights[i], reverse=True)
    total = 0.0
    selected = []
    for i in order:
        if capacity <= 0:
            break
        take_weight = min(weights[i], capacity)
        fraction = take_weight / weights[i]
        total += benefits[i] * fraction

        selected.append((i + 1, fraction))
        capacity -= take_weight
    return total, selected



def knapsack_bruteforce(weights, benefits, capacity):
    best = 0
    selected = []
    n = len(weights)
    for mask in range(1 << n):
        weight, benefit = 0, 0
        chosen = []
        for i in range(n):
            if mask & (1 << i):
                weight += weights[i]
                benefit += benefits[i]
                chosen.append(i + 1)
        if weight <= capacity and benefit > best:
            best = benefit
            selected = chosen
    return best, selected



def knapsack_01(weights, benefits, W):
    n = len(weights)
    B = [[0] * (W + 1) for _ in range(n + 1)]
    # 위 초기화로 B[0][w]=0, B[i][0]=0을 한 번에 처리합니다.
    for i in range(1, n + 1):
        wi = weights[i - 1]
        bi = benefits[i - 1]
        for w in range(W + 1):
            if wi <= w:
                if bi + B[i - 1][w - wi] > B[i - 1][w]:
                    B[i][w] = bi + B[i - 1][w - wi]
                else:
                    B[i][w] = B[i - 1][w]
            else:
                B[i][w] = B[i - 1][w]

    
    selected = []
    w = W
    for i in range(n, 0, -1):
        if B[i][w] != B[i - 1][w]:
            selected.append(i)
            w -= weights[i - 1]
    selected.reverse()
    return B[n][W], selected, B



def build_huffman(text):
    from collections import Counter
    import heapq

    heap = []
    serial = 0
    for char, frequency in sorted(Counter(text).items()):
        
        heapq.heappush(heap, (frequency, serial, char))
        serial += 1
    if not heap:
        return {}, None

    while len(heap) > 1:
        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (freq1 + freq2, serial, (left, right)))
        serial += 1

    root = heap[0][2]
    codes = {}

    def visit(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix or "0"
            return
        visit(node[0], prefix + "0")
        visit(node[1], prefix + "1")

    visit(root, "")
    return codes, root


def huffman_encode(text, codes):
    return "".join(codes[char] for char in text)


def huffman_decode(bits, root):
    if root is None:
        if bits:
            raise ValueError("빈 트리에는 비트열이 없어야 합니다.")
        return ""
    if isinstance(root, str):
        if any(bit != "0" for bit in bits):
            raise ValueError("문자 하나의 코드는 0입니다.")
        return root * len(bits)

    result = []
    node = root
    for bit in bits:
        if bit not in "01":
            raise ValueError("0과 1만 사용할 수 있습니다.")
        node = node[int(bit)]
        if isinstance(node, str):
            result.append(node)
            node = root
    if node is not root:
        raise ValueError("문자 코드 중간에서 비트열이 끝났습니다.")
    return "".join(result)


if __name__ == "__main__":
    print("11장: 탐욕 알고리즘")
    print("800원 Greedy:", greedy_change(800, [500, 100, 50, 10]))
    print("400원 동전 추가 시 Greedy:",
          greedy_change(800, [500, 400, 100, 50, 10]))
    print("같은 동전의 DP 최소 개수:",
          minimum_coins(800, (500, 400, 100, 50, 10))[0])
    print("2원/5원 DP, 금액 0~15:", minimum_coins(15)[1])
    print("분할 가능 배낭:",
          fractional_knapsack([3, 5, 3, 4], [15, 20, 9, 14], 10))
    weights, benefits, W = [2, 3, 4, 5], [3, 4, 5, 6], 5
    print("0/1 배낭 완전 탐색:", knapsack_bruteforce(weights, benefits, W))
    maximum, selected, B = knapsack_01(weights, benefits, W)
    print("0/1 배낭 DP: 최대 이익/물건 번호:", maximum, selected)
    for row in B:
        print(row)
    text = "aaabaacdd"
    codes, root = build_huffman(text)
    bits = huffman_encode(text, codes)
    print("허프만 코드:", codes)
    print("인코딩:", bits, f"({len(bits)} bits)")
    print("디코딩:", huffman_decode(bits, root))

