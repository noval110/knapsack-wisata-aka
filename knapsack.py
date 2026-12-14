"""Implementasi algoritma 0/1 Knapsack versi rekursif dan iteratif (Dynamic Programming).

Kode ini sama dengan yang digunakan pada notebook Tubes_AKA_Knapsack.ipynb.
"""


def knapsack_rekursif(harga, rating, W, n):
    """Versi rekursif, kompleksitas O(2^n)."""
    if n == 0 or W == 0:
        return 0
    if harga[n - 1] > W:
        return knapsack_rekursif(harga, rating, W, n - 1)
    ambil = rating[n - 1] + knapsack_rekursif(harga, rating, W - harga[n - 1], n - 1)
    tidak_ambil = knapsack_rekursif(harga, rating, W, n - 1)
    return max(ambil, tidak_ambil)


def knapsack_iteratif(harga, rating, W):
    """Versi iteratif (Dynamic Programming), kompleksitas O(n*W).

    Mengembalikan total rating terbesar dan indeks destinasi yang terpilih.
    """
    n = len(harga)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(W + 1):
            dp[i][w] = dp[i - 1][w]
            if harga[i - 1] <= w:
                dp[i][w] = max(dp[i][w], rating[i - 1] + dp[i - 1][w - harga[i - 1]])

    terpilih = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            terpilih.append(i - 1)
            w -= harga[i - 1]
    return dp[n][W], terpilih[::-1]
