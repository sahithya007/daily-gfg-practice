# Binary Heap Operations — Medium
# https://www.geeksforgeeks.org/problems/operations-on-binary-min-heap/1
# Accepted 2026-11-26 (1115/1115 tests), Python 3
class MinHeap:
    def __init__(self, c):
        self.heap_size = 0
        self.capacity = c
        self.harr = [0] * c

    def parent(self, i):
        return (i - 1) // 2

    def left(self, i):
        return 2 * i + 1

    def right(self, i):
        return 2 * i + 2

    def insertKey(self, k):
        if self.heap_size == self.capacity:
            return
        self.heap_size += 1
        i = self.heap_size - 1
        self.harr[i] = k
        while i != 0 and self.harr[self.parent(i)] > self.harr[i]:
            self.harr[i], self.harr[self.parent(i)] = self.harr[self.parent(i)], self.harr[i]
            i = self.parent(i)

    def extractMin(self):
        if self.heap_size <= 0:
            return -1
        if self.heap_size == 1:
            self.heap_size -= 1
            return self.harr[0]
        root = self.harr[0]
        self.harr[0] = self.harr[self.heap_size - 1]
        self.heap_size -= 1
        self.MinHeapify(0)
        return root

    def deleteKey(self, i):
        if i < 0 or i >= self.heap_size:
            return
        self.decreaseKey(i, float('-inf'))
        self.extractMin()

    def decreaseKey(self, i, new_val):
        self.harr[i] = new_val
        while i != 0 and self.harr[self.parent(i)] > self.harr[i]:
            self.harr[i], self.harr[self.parent(i)] = self.harr[self.parent(i)], self.harr[i]
            i = self.parent(i)

    def MinHeapify(self, i):
        l = self.left(i)
        r = self.right(i)
        smallest = i
        if l < self.heap_size and self.harr[l] < self.harr[smallest]:
            smallest = l
        if r < self.heap_size and self.harr[r] < self.harr[smallest]:
            smallest = r
        if smallest != i:
            self.harr[i], self.harr[smallest] = self.harr[smallest], self.harr[i]
            self.MinHeapify(smallest)
