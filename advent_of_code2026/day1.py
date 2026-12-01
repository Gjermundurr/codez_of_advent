import math

with open('puzzle/1.txt', 'r') as f:
    id_list =  list(f.read().split('\n'))

id_dict = {}
for x in id_list:
    if x not in id_dict.keys():
        id_dict[x] = 1
    else:
        id_dict[x] += 1

dict_list = sorted([(v, k) for k,v in id_dict.items()], reverse=True)
most_common = [int(x[1]) for x in dict_list[0:3]]
least_common = [int(x[1]) for x in dict_list[-3:]]
part_one_answer = math.prod(most_common)
part_two_answer = math.prod(least_common)

print('Part one:', part_one_answer)
print('Part two:', part_two_answer)