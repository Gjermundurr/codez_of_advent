import math

with open('advent_of_code2026/puzzle/1.txt', 'r') as f:
    id_list =  list(f.read().split('\n'))

id_dict = {}
for x in id_list:
    if x not in id_dict.keys():
        id_dict[x] = 1
    else:
        id_dict[x] += 1

ids_sorted = sorted([(v, int(k)) for k,v in id_dict.items()], reverse=True)
most_common = [x[1] for x in ids_sorted[0:3]]
least_common = [x[1] for x in ids_sorted[-3:]]

print('Part one:', math.prod(most_common))
print('Part two:', math.prod(least_common))