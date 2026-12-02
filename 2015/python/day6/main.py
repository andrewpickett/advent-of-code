from utils.timers import run_with_timer, get_data_with_timer


def get_data(f):
	return [{
		'i':'on' if 'turn on' in x.strip() else ('off' if 'turn off' in x.strip() else 'toggle'),
		's':tuple(map(int, x.strip().split(' ')[1 if 'toggle' in x else 2].split(','))),
		'e':tuple(map(int, x.strip().split(' ')[3 if 'toggle' in x else 4].split(',')))
	} for x in f.readlines()]


def build_grid(d, op_func):
	grid = [0] * 1_000_000
	for instruction in d:
		x1, y1 = instruction['s']
		x2, y2 = instruction['e']
		width = x2 - x1 + 1
		for y in range(y1, y2 + 1):
			start = y * 1000 + x1
			grid[start : start + width] = op_func(grid, start, width, instruction['i'])
	return grid


def set_grid_val1(grid, start, width, ins):
	if 'on' == ins:
		return [1] * width
	elif 'off' in ins:
		return [0] * width
	else:
		return [1 - val for val in grid[start : start + width]]


def set_grid_val2(grid, start, width, ins):
	if 'on' == ins:
		return [val + 1 for val in grid[start : start + width]]
	elif 'off' == ins:
		return [val - 1 if val > 0 else 0 for val in grid[start : start + width]]
	else:
		return [val + 2 for val in grid[start : start + width]]


def part_one(d):
	return build_grid(d, set_grid_val1).count(1)


def part_two(d):
	return sum(build_grid(d, set_grid_val2))


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
