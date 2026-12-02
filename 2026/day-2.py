# Part one
def distance_travelled(data):
    waypoints = 'roygbv'

    curr_pos = 0
    distance = 0

    for w in data:
        waypoint_pos = waypoints.find(w)
        if waypoint_pos > curr_pos:
            distance += (waypoint_pos - curr_pos)
        else:
            distance += (len(waypoints[curr_pos+1:]) + waypoint_pos + 1)

        curr_pos = waypoint_pos

    print('Part one:', distance)


# Part two
def distance_travelled_with_rearranged_program(data):
    waypoints = 'roygbv'
    ranking = 'rvbgyo'

    rearranged_program = sorted(data, key=ranking.find)
    curr_pos = 0
    distance = 0

    for w in rearranged_program:
        waypoint_pos = waypoints.find(w)
        if waypoint_pos > curr_pos:
            distance += (waypoint_pos - curr_pos)
        else:
            distance += (len(waypoints[curr_pos+1:]) + waypoint_pos + 1)

        curr_pos = waypoint_pos

    print('Part two:', distance)


def main():
    with open('inputs/day-2.in', 'r') as file:
        data = [_ for _ in file.read().strip()]

    distance_travelled(data)
    distance_travelled_with_rearranged_program(data)


if __name__ == '__main__':
    main()
