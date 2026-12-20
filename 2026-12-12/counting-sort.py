# Counting Sort (Easy)
# https://www.geeksforgeeks.org/problems/counting-sort/1

class Solution:
    def countingSort(self, names, marks):
        buckets = [[] for _ in range(101)]
        for name, mark in zip(names, marks):
            buckets[mark].append(name)
        sorted_names = []
        sorted_marks = []
        for mark, bucket in enumerate(buckets):
            for name in bucket:
                sorted_names.append(name)
                sorted_marks.append(mark)
        names[:] = sorted_names
        marks[:] = sorted_marks
        return names, marks
