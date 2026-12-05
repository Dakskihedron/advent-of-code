import math


# Part one
def merge(original, generated):
    a = list(original)
    b = list(generated)

    for i in range(len(a)):
        if a[i] == '?':
            a[i] = b[i]

    return ''.join(a)


def traverse(barcode, block, colour):
    bc_len = len(barcode)
    block = block.replace('?', colour, 1)

    if block.find('?') == -1:
        bc_gen = block * math.ceil(bc_len / len(block))
        block_u = merge(barcode, bc_gen)

        if bc_gen[:bc_len] == block_u:
            return len(block)
        else:
            return float('inf')
    else:
        return min(
            traverse(barcode, block, 'r'),
            traverse(barcode, block, 'o'),
            traverse(barcode, block, 'y'),
            traverse(barcode, block, 'g'),
            traverse(barcode, block, 'b'),
            traverse(barcode, block, 'v')
        )


def total_number_of_instr(data):
    total = 0

    for bc in data:
        for i in range(1, len(bc) + 1):
            block = bc[:i]

            result = min(
                traverse(bc, block, 'r'),
                traverse(bc, block, 'o'),
                traverse(bc, block, 'y'),
                traverse(bc, block, 'g'),
                traverse(bc, block, 'b'),
                traverse(bc, block, 'v')
            )

            if result and result != float('inf'):
                total += result
                break

    print('Part one:', total)


# Part two
def smallest_number_of_instr_for_one_barcode(data):
    data = ''.join(data)
    total = 0

    for n in range(1, len(data)):
        r = len(data) % n

        seq = data if r == 0 else data[:len(data)-r]
        sub_strs = [data[i:i+n] for i in range(0, len(seq), n)]
        success = False

        for i in range(n):
            h = set([s[i] for s in sub_strs])

            if len(h) > 2:
                success = False
                break
            elif len(h) == 2 and '?' in h:
                success = True
            elif len(h) == 2:
                success = False
                break
            else:
                success = True

        if success:
            total = n
            break

    print('Part two:', total)


def main():
    with open('inputs/day-4.in', 'r') as file:
        data = file.read().strip().split('\n')

    total_number_of_instr(data)
    smallest_number_of_instr_for_one_barcode(data)


if __name__ == '__main__':
    main()
