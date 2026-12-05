import itertools
import math


# Part one
def sum_of_reachable_numbers_at_most_three_presses(data):
    values = set()
    instr_sets = []

    for i in range(1, 4):
        instr_sets.extend(itertools.product(data, repeat=i))

    for instr_set in instr_sets:
        value = '0'

        for instr in instr_set:
            if instr.isdigit():
                if value == '0':
                    value = instr
                else:
                    value += instr
            elif instr[0] == '*':
                if value != '0':
                    value = str(int(value) * int(instr[1:]))
            elif instr[0] == '/':
                if value != '0':
                    value = str(math.floor(int(value) / int(instr[1:])))
            elif '->' in instr:
                a, b = instr.split('->')
                value = value.replace(a, b)
            elif instr == 'oct':
                value = str(oct(int(value)))[2:]
            else:
                if len(value) == 1:
                    value = '0'
                else:
                    value = value[:-1]

        values.add(int(value))

    print('Part one:', sum(values))


# Part two
def sum_of_reachable_numbers_any_presses(data):
    stack = []
    seen = set()
    values = set()

    for instr in data:
        stack.append(('0', instr))

    while len(stack) != 0:
        params = stack.pop(0)

        if params in seen:
            continue

        value, instr = params
        new_value = value

        if instr.isdigit():
            if new_value == '0':
                new_value = instr
            else:
                new_value += instr
        elif instr[0] == '*':
            if new_value != '0':
                new_value = str(int(new_value) * int(instr[1:]))
        elif instr[0] == '/':
            if new_value != '0':
                new_value = str(math.floor(int(new_value) / int(instr[1:])))
        elif '->' in instr:
            a, b = instr.split('->')
            new_value = new_value.replace(a, b)
        elif instr == 'oct':
            new_value = str(oct(int(new_value)))[2:]
        else:
            if len(new_value) == 1:
                new_value = '0'
            else:
                new_value = new_value[:-1]

        if len(new_value) > 4:
            continue

        values.add(int(new_value))
        seen.add(params)

        for instr in data:
            stack.append((new_value, instr))

    print('Part two:', sum(values))


def main():
    with open('inputs/day-5.in', 'r') as file:
        data = file.read().strip().split(' ')
        data = [_.replace('[', '').replace(']', '') for _ in data]

    sum_of_reachable_numbers_at_most_three_presses(data)
    sum_of_reachable_numbers_any_presses(data)


if __name__ == '__main__':
    main()
