
with open('advent_of_code2026/puzzle/2.txt', 'r') as f:
    program = f.read()

waypoints = 'roygbv'
distance = {l:dict() for l in waypoints}
for l in waypoints:
    wp = waypoints.split(l)
    wp.append(wp[0])
    wp.pop(0)
    wp.insert(0, l)
    wp_start = ''.join(wp)
    for w in wp_start:
        if l == w:
            d = 6
        else:
            d = wp_start.index(w)
        distance[l][w] = d

def check_distance(distance: dict, program: str, waypoints: str):
    sum = 0
    current = waypoints[0]
    for nxt in program:
        sum += distance[current][nxt]
        current = nxt
    return sum

print('part one:', check_distance(distance, program, waypoints))

# 'rvbgyo'
longest_waypoints = waypoints[0]
program_list = list(program)
start = waypoints[0]
for i in waypoints:
    points = [(v,k) for k,v in distance[l].items() if k != l]
    nxt, _ = sorted(points, reverse=True)[0]
    print(nxt, _)
        
#for l in waypoints:
#    longest_i = waypoints.index(l) + (len(waypoints))  % len(waypoints) - 1
#    nxt = waypoints[longest_i]
#    print(f'l: {l}, i: {longest_i}, nxt: {nxt}')
#    longest_program +=  nxt * program_list.count(nxt)

#print('part two:', check_distance(distance, longest_program, waypoints))