import random
import time

sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
runs = 5

def insertion_sort(arr):
    a = arr[:]
    comps = 0
    shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comps, shifts


def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res += left[i:]
    res += right[j:]
    return res


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    return merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))


def get_input(kind, n):
    if kind == "sorted":
        return list(range(n))
    if kind == "reverse":
        return list(range(n, 0, -1))
    arr = list(range(n))
    random.shuffle(arr)
    return arr


def avg_time(f, arr):
    total = 0
    for _ in range(runs):
        start = time.perf_counter()
        f(arr)
        total += time.perf_counter() - start
    return total / runs


kinds = ["sorted", "reverse", "random"]
file = open("results.csv", "w")
file.write("input,n,insertion_time,merge_time,comparisons,shifts,n_squared,n_log_n\n")

for kind in kinds:
    for n in sizes:
        arr = get_input(kind, n)
        t = avg_time(insertion_sort, arr)
        mt = avg_time(merge_sort, arr)
        res, c, s = insertion_sort(arr)
        assert res == sorted(arr)
        n2 = n * n
        nlogn = n * (n.bit_length() - 1)
        file.write(f"{kind},{n},{t},{mt},{c},{s},{n2},{nlogn}\n")
        print(kind, n, round(t, 5), round(mt, 5), c, s)

file.close()
print("saved results.csv")