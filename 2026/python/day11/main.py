from functools import reduce

from utils.timers import run_with_timer, get_data_with_timer

def get_data(f):
	return [x.strip() for x in f.readlines()]


def part_one(d):
	return reduce(run_instruction, d, 2026)


def run_instruction(accumulator, instruction):
	ops = instruction.split(" ")
	if perform_comparison(ops, accumulator):
		accumulator = accumulator + int(ops[4]) if ops[2] == "acc" else int(ops[2]) - accumulator
	return accumulator


def perform_comparison(inst, accumulator):
	return (len(inst) == 5) or (accumulator > int(inst[8]) if inst[7] == ">" else accumulator < int(inst[8]))


def part_two(d):
	valid_ranges = [(2026, 2026)]
	for instruction in d[::-1]:
		ops = instruction.split(" ")
		low = float("-inf")
		high = float("inf")
		new_ranges = []
		if len(ops) == 9:
			if ops[7] == "<":
				high = int(ops[8]) - 1
			elif ops[7] == ">":
				low = int(ops[8]) + 1

		for a, b in valid_ranges:
			newa, newb = (a-int(ops[4]), b-int(ops[4])) if ops[2] == "acc" else (int(ops[2])-b, int(ops[2])-a)
			if max(newa, low) <= min(newb, high):
				new_ranges.append((max(newa, low), min(newb, high)))
			if len(ops) == 9:
				if ops[7] == "<" and max(a, int(ops[8])) <= b:
					new_ranges.append((max(a, int(ops[8])), b))
				if ops[7] == ">" and a <= min(b, int(ops[8])):
					new_ranges.append((a, min(b, int(ops[8]))))
		valid_ranges = merge_ranges(new_ranges)
	return sum(b - a+1 for a, b in valid_ranges)


def merge_ranges(ranges):
	merged = []
	for start, end in sorted(ranges):
		if merged and start <= merged[-1][1] + 1:
			merged[-1] = (merged[-1][0], max(merged[-1][1], end))
		else:
			merged.append((start, end))
	return merged


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
