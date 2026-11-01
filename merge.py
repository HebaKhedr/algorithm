import csv
import os
import random
import time


def make_prices_file(name, days):
    price = 100
    f = open(name, "w", newline="")
    w = csv.writer(f)
    w.writerow(["day", "price"])
    for d in range(days):
        price = max(1, price + random.randint(-5, 5))
        w.writerow([d, price])
    f.close()


def read_prices(name):
    prices = []
    f = open(name)
    r = csv.reader(f)
    next(r)
    for row in r:
        prices.append(int(row[1]))
    f.close()
    return prices


def cross(diffs, lo, mid, hi):
    left_sum = float("-inf")
    total = 0
    left_i = mid
    for i in range(mid, lo - 1, -1):
        total += diffs[i]
        if total > left_sum:
            left_sum = total
            left_i = i
    right_sum = float("-inf")
    total = 0
    right_i = mid + 1
    for j in range(mid + 1, hi + 1):
        total += diffs[j]
        if total > right_sum:
            right_sum = total
            right_i = j
    return left_sum + right_sum, left_i, right_i


def max_sub(diffs, lo, hi):
    if lo == hi:
        return diffs[lo], lo, hi
    mid = (lo + hi) // 2
    left = max_sub(diffs, lo, mid)
    right = max_sub(diffs, mid + 1, hi)
    mixed = cross(diffs, lo, mid, hi)
    return max(left, right, mixed, key=lambda x: x[0])


def best_dc(prices):
    diffs = [prices[i + 1] - prices[i] for i in range(len(prices) - 1)]
    profit, start, end = max_sub(diffs, 0, len(diffs) - 1)
    if profit <= 0:
        return 0, -1, -1
    return profit, start, end + 1


def best_linear(prices):
    min_price = prices[0]
    min_day = 0
    best = 0
    buy = -1
    sell = -1
    for i in range(1, len(prices)):
        if prices[i] - min_price > best:
            best = prices[i] - min_price
            buy = min_day
            sell = i
        if prices[i] < min_price:
            min_price = prices[i]
            min_day = i
    return best, buy, sell


def timeit(f, prices, runs=5):
    total = 0
    for _ in range(runs):
        start = time.perf_counter()
        f(prices)
        total += time.perf_counter() - start
    return total / runs


if not os.path.exists("prices.csv"):
    make_prices_file("prices.csv", 1000)

prices = read_prices("prices.csv")

p1, b1, s1 = best_dc(prices)
p2, b2, s2 = best_linear(prices)

print("days:", len(prices))
print("divide and conquer -> buy day", b1, "sell day", s1, "profit", p1)
print("linear scan        -> buy day", b2, "sell day", s2, "profit", p2)
print("same profit:", p1 == p2)

print()
print("n", "divide&conquer(s)", "linear(s)", sep="\t")
for n in [1000, 10000, 100000, 500000]:
    make_prices_file("temp.csv", n)
    data = read_prices("temp.csv")
    assert best_dc(data)[0] == best_linear(data)[0]
    print(n, round(timeit(best_dc, data), 5), round(timeit(best_linear, data), 5), sep="\t")

os.remove("temp.csv")