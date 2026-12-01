from collections import defaultdict
import math


# Part one
def product_of_most_common_ids(data):
    counts = defaultdict(lambda: 0)

    for i in data:
        counts[i] += 1

    product = math.prod(sorted(counts, key=counts.get, reverse=True)[:3])

    print('Part one:', product)


# Part two
def product_of_least_common_ids(data):
    counts = defaultdict(lambda: 0)

    for i in data:
        counts[i] += 1

    product = math.prod(sorted(counts, key=counts.get)[:3])

    print('Part two:', product)


def main():
    with open('inputs/day-1.in', 'r') as file:
        data = file.read().strip().split('\n')
        data = [int(_) for _ in data]

    product_of_most_common_ids(data)
    product_of_least_common_ids(data)


if __name__ == '__main__':
    main()
