with open('ids.txt', 'r') as file:
    ids = file.read().splitlines()
ids = [int(num) for num in ids]

from collections import Counter

bottom_3 = sorted(counter.items(), key = lambda x: x[1])[:3]
bottom_3_nums = [num for num, count in bottom_3]
print(bottom_3_nums)

666 * 548 * 415
