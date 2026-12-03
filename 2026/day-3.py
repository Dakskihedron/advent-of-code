# Part one
def number_of_squares(data):
    data_length = len(data)
    count = 0

    for y in range(data_length):
        for x in range(data_length):
            if data[y][x] != '#':
                continue

            j = y + 1
            i = x + 1

            while j < data_length and i < data_length:
                if data[j][i] == '#' and data[y][i] == '#' and data[j][x] == '#':
                    count += 1

                j += 1
                i += 1

    print('Part one:', count)


# Part two
def number_of_squares_including_rotated(data):
    data_length = len(data)
    count = 0

    for y in range(data_length):
        for x in range(data_length):
            if data[y][x] != '#':
                continue

            for j in range(y, data_length):
                for i in range(x + 1, data_length):
                    if data[j][i] == '#':
                        vector_y, vector_x = j - y, i - x

                        p2_y, p2_x = y + vector_x, x - vector_y
                        p3_y, p3_x = j + vector_x, i - vector_y

                        if (p2_y < 0 or p2_y > data_length-1 or
                            p2_x < 0 or p2_x > data_length-1 or
                            p3_y < 0 or p3_y > data_length-1 or
                            p3_x < 0 or p3_x > data_length-1):
                            continue

                        if data[p2_y][p2_x] == '#' and data[p3_y][p3_x] == '#':
                            count += 1

    print('Part two:', count)


def main():
    with open('inputs/day-3.in', 'r') as file:
        data = file.read().strip().split('\n')
        data = [[_ for _ in _] for _ in data]

    number_of_squares(data)
    number_of_squares_including_rotated(data)


if __name__ == '__main__':
    main()
