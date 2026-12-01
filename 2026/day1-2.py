from collections import Counter
import heapq,sys
numbers = [int(x) for x in iter(input, '')]

freq_map = Counter(numbers)
heap = []

for key,val in freq_map.items():
    if len(heap) < 3:
        heapq.heappush(heap,(-val,key))
    else:
        heapq.heappushpop(heap,(-val,key))
print(heap[0][1]*heap[1][1]*heap[2][1])
