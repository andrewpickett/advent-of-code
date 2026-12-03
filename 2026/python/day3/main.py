from utils.timers import run_with_timer, get_data_with_timer
from utils.grid import Grid, Point

def get_data(f):
	g = Grid(file=f)
	return {'d':[(x.col, x.row) for x in g.get_points() if x.value == "#"], 'h': g.height}


def part_one(d):
	squares = 0
	for i, x in enumerate(d['d']):
		for y in [z for z in d['d'][i+1:] if x[1] == z[1]]:
			if (x[0], x[1] + (y[0] - x[0])) in d['d'] and (y[0], x[1] + (y[0] - x[0])) in d['d']:
				squares += 1
	return squares


def part_two(d):
	squares = 0
	for i, x in enumerate(d['d']):
		for y in [z for z in d['d'][i+1:] if x[0] < z[0] and x[1] <= z[1]]:
			col_diff = y[1] - x[1]
			if x[0]-col_diff >= 0 and y[0]-col_diff >= 0 and y[1]+(y[0]-x[0]) < d['h']:
				row_diff = y[0] - x[0]
				if (y[0]-col_diff, y[1]+row_diff) in d['d'] and (x[0]-col_diff, x[1]+row_diff) in d['d']:
					squares += 1
	return squares


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
