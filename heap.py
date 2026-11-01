import random


class MaxHeap:
    def __init__(self):
        self.data = []

    def size(self):
        return len(self.data)

    def is_empty(self):
        return len(self.data) == 0

    def parent(self, i):
        return (i - 1) // 2

    def left(self, i):
        return 2 * i + 1

    def right(self, i):
        return 2 * i + 2

    def sift_up(self, i):
        while i > 0 and self.data[self.parent(i)] < self.data[i]:
            p = self.parent(i)
            self.data[p], self.data[i] = self.data[i], self.data[p]
            i = p

    def sift_down(self, i):
        n = len(self.data)
        while True:
            l = self.left(i)
            r = self.right(i)
            largest = i
            if l < n and self.data[l] > self.data[largest]:
                largest = l
            if r < n and self.data[r] > self.data[largest]:
                largest = r
            if largest == i:
                break
            self.data[i], self.data[largest] = self.data[largest], self.data[i]
            i = largest

    def insert(self, item):
        self.data.append(item)
        self.sift_up(len(self.data) - 1)

    def extract_max(self):
        if self.is_empty():
            return None
        top = self.data[0]
        last = self.data.pop()
        if not self.is_empty():
            self.data[0] = last
            self.sift_down(0)
        return top

    def peek(self):
        if self.is_empty():
            return None
        return self.data[0]


class Scheduler:
    def __init__(self):
        self.heap = MaxHeap()
        self.counter = 0
        self.clock = 0

    def add_task(self, name, priority):
        self.counter += 1
        self.heap.insert((priority, -self.counter, name))
        print(f"[t={self.clock}] INSERT  {name} (priority {priority})")

    def run_next(self):
        task = self.heap.extract_max()
        if task is None:
            print(f"[t={self.clock}] CPU idle, no tasks waiting")
            return None
        priority, _, name = task
        self.clock += 1
        print(f"[t={self.clock}] RUN     {name} (priority {priority})")
        return name

    def waiting(self):
        return self.heap.size()


print("--- demo 1: fixed tasks ---")
s = Scheduler()
s.add_task("compile project", 5)
s.add_task("play music", 2)
s.add_task("antivirus scan", 3)
s.add_task("system update", 8)
s.add_task("print document", 4)

s.run_next()
s.run_next()

s.add_task("incoming call", 10)
s.add_task("backup files", 1)

while s.waiting() > 0:
    s.run_next()
s.run_next()

print()
print("--- demo 2: same priority runs in arrival order ---")
s2 = Scheduler()
for name in ["A", "B", "C"]:
    s2.add_task("task " + name, 5)
while s2.waiting() > 0:
    s2.run_next()

print()
print("--- test: heap order vs sorted order on random data ---")
for trial in range(5):
    h = MaxHeap()
    nums = [random.randint(1, 100) for _ in range(200)]
    for x in nums:
        h.insert(x)
    out = []
    while not h.is_empty():
        out.append(h.extract_max())
    assert out == sorted(nums, reverse=True)
    print("trial", trial + 1, "ok")