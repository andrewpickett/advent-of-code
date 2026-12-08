from math import isqrt

from utils.timers import run_with_timer, get_data_with_timer

def get_data(f):
	lines = f.readlines()
	return {"seed": lines[0].strip().split(" ")[1], "start": int(lines[1].strip().split(" ")[2]), "length": int(lines[2].strip().split(" ")[2]), "offset": 100000000000000}


def part_one(d):
	return "".join(get_character(d["seed"], d["start"] - 1 + i) for i in range(d["length"]))


def part_two(d):
	return "".join(get_character(d["seed"], d["start"] - 1 + d["offset"] + i) for i in range(d["length"]))


def get_character(seed, c_idx):
	while c_idx >= len(seed):
		appended_idx = c_idx - len(seed) + 1
		step_num = (isqrt(8 * appended_idx + 1) - 1) // 2
		while step_num * (step_num + 1) // 2 < appended_idx:
			step_num += 1
		while step_num > 1 and step_num * (step_num - 1) // 2 >= appended_idx:
			step_num -= 1
		k = c_idx - (len(seed) + step_num * (step_num - 1) // 2)
		c_idx = 2 * step_num - 2 - k
	return seed[c_idx]


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
