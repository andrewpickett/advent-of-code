from utils.timers import run_with_timer, get_data_with_timer
import itertools
import math

def get_data(f):
	return [x.strip() for x in f.readlines()]


def part_one(d):
	return sum(find_min_sequence_size(x) for x in d)


def part_two(d):
	return find_min_sequence_size("".join(d))


def find_min_sequence_size(instruction):
	min_size = len(instruction)
	for x in range(1, len(instruction) + 1):
		sequence = [0] * x
		valid = True
		for i, c in enumerate(instruction):
			if c == "?":
				continue
			r = i % x
			if sequence[r] == 0:
				sequence[r] = c
			elif sequence[r] != c:
				valid = False
				break
		if valid:
			min_size = x
			break
	return min_size


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
