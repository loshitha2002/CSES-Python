import sys
input = sys.stdin.readline

MOD = 10**9 + 7
PRIMES = [31, 37, 43]
NUMP = 3

def main():
    S = input().strip()
    T = input().strip()
    N, M = len(S), len(T)
    if M > N:
        print(0)
        return

    maxN = N + 5
    pw = [[1] * maxN for _ in range(NUMP)]
    for p in range(NUMP):
        for i in range(1, maxN):
            pw[p][i] = (pw[p][i - 1] * PRIMES[p]) % MOD

    # Initial hash of first window and pattern
    sh = [0] * NUMP
    th = [0] * NUMP
    for i in range(M):
        cS = ord(S[i]) - 96   # 'a' -> 1
        cT = ord(T[i]) - 96
        for p in range(NUMP):
            sh[p] = (sh[p] + cS * pw[p][M - i - 1]) % MOD
            th[p] = (th[p] + cT * pw[p][M - i - 1]) % MOD

    def hashes_equal():
        for p in range(NUMP):
            if sh[p] != th[p]:
                return False
        return True

    cnt = 0
    if hashes_equal():
        cnt += 1

    # Sliding window
    for i in range(M, N):
        c_out = ord(S[i - M]) - 96
        c_in = ord(S[i]) - 96
        for p in range(NUMP):
            sh[p] = (sh[p] * PRIMES[p] - c_out * pw[p][M] + c_in + MOD * 3) % MOD
        if hashes_equal():
            cnt += 1

    print(cnt)

if __name__ == "__main__":
    main()
