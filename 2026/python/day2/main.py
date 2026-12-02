from utils.timers import run_with_timer, get_data_with_timer

COLORS = "roygbv"

def get_data(f):
	return f.readline().strip()


def part_one(d):
	return calc_distance(d)


def part_two(d):
	new_pattern = COLORS[0]+COLORS[:0:-1]
	return calc_distance("".join(x*d.count(x) for x in new_pattern))


def calc_distance(d):
	curr_idx = 0
	distance = 0
	for x in d:
		next_idx = (COLORS*2)[curr_idx+1:].index(x) + (curr_idx+1)
		distance += (next_idx - curr_idx)
		curr_idx = next_idx % len(COLORS)
	return distance


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
