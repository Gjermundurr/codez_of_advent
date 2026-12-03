
#   """
#   #.#.#
#   .....
#   #.#..
#   #..##
#   .....
#   """

with open('advent_of_code2026/sample/3.txt', 'r') as f:
    grid = f.read().split('\n')
    x_len = len(grid)
    y_len = len(grid[0])

trees = list()
for x in range(len(grid)):
    for y in range(len(grid[0])):
        c = grid[x][y]
        if c != '#':
            continue
        trees.append((x,y))

print('trees:', trees)
x_nums = [x[0] for x in trees]
y_nums = [y[1] for y in trees]

print('x_nums:', x_nums)
squares = 
for num in x_nums:
    num_nums = [(xy[0],xy[1]) for xy in trees if xy[0] == num]
    print(num_nums)







count = 1 # (x,y)
# trees=[(0,0), (0,2), (0,4), (2,0), (2,2), (3,0), (3,3), (3,4)]

# check first row       (0,0), (0,2), (0,4)
# fetch all y matching  (2,0), (2,2), (3,0), (3,4)

# (0,0)(0,4)
# (3,0)(3,4)