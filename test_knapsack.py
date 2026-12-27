import random

from knapsack import knapsack_iteratif, knapsack_rekursif


def test_kedua_versi_sama():
    acak = random.Random(0)
    for _ in range(200):
        n, W = acak.randint(0, 10), acak.randint(0, 100)
        harga = [acak.randint(1, 60) for _ in range(n)]
        rating = [acak.randint(30, 50) / 10 for _ in range(n)]
        total, idx = knapsack_iteratif(harga, rating, W)
        assert abs(total - knapsack_rekursif(harga, rating, W, n)) < 1e-9
        assert abs(total - sum(rating[i] for i in idx)) < 1e-9
        assert sum(harga[i] for i in idx) <= W