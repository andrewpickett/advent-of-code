from typing import Callable, Optional

from utils.grid import Grid, Point, astar
from utils.timers import run_with_timer, get_data_with_timer

def get_data(f):
	return [[list(y.strip()) for y in x.split("\n") if y.strip() != ""] for x in [r.strip() for r in f.read().split("\n\n") if r.strip() != ""]]


def part_one(d):
	p = 1
	for region in d:
		g = Grid(values=region)
		g.set_neighbors_for_all()
		start_points = [p for p in g.get_points() if p.value == "@"]
		end_points = [p for p in g.get_points() if p.value == "S"]
		p *= sum(len(v)-1 for v in [astar(g, start, end_points[i]) for i, start in enumerate(start_points)])
	return p


def part_two(d):
	return


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
