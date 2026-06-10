def solve():
    import sys

    input_data = sys.stdin.read().split()
    if not input_data:
        return

    N = int(input_data[0])
    K = int(input_data[1])

    MOD = 10**9 + 7
    total_rows = 1 << N

    if K > total_rows:
        print(0)
        return

    if K > total_rows - K:
        K = total_rows - K

    numerator = 1
    denominator = 1

    for i in range(K):
        numerator = (numerator * (total_rows - i)) % MOD
        denominator = (denominator * (i + 1)) % MOD

    ans = (numerator * pow(denominator, MOD - 2, MOD)) % MOD
    print(ans)


if __name__ == "__main__":
    solve()
