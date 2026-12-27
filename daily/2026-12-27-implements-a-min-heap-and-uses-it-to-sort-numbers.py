# This program sorts a list of numbers using a min-heap.

import heapq

def heap_sort(numbers):
    heapq.heapify(numbers)
    return [heapq.heappop(numbers) for _ in range(len(numbers))]

# Example usage:
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
sorted_numbers = heap_sort(numbers)
print(sorted_numbers)
