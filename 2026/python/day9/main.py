import sys
from collections import deque

from utils.grid import Grid
from utils.timers import run_with_timer, get_data_with_timer

sys.setrecursionlimit(10000)

PRINT_TIMES = {
	"|": 2,
	"-": 3,
	"F": 5,
	"7": 7,
	"L": 11,
	"J": 13,
	"rf": 1,
	"cf": 1000,
	"#": 0,
	".": 0
}

VALID_VALUES = ["|", "-", "F", "7", "L", "J"]


def get_data(f):
	all_lines = [x.strip() for x in f.readlines()]
	rows = []
	v = 0
	o = 0
	for i, line in enumerate(all_lines):
		v += len(line) - line.count("#")
		o += line.count(".")
		if i == 0:
			rows.append(["#"] * (len(line)+2))
		row = [x for x in list(line)]
		rows.append(["#", *list(row), "#"])
		if i == len(all_lines) - 1:
			rows.append(["#"] * (len(line)+2))
	print("Initial Corrupt:", o)
	return {"g": rows, "v": v}


def part_one(d):
	deduce_traces(d["g"])
	return calculate_print_time(d["g"])


def deduce_traces(g):
	traces_deduced = 1
	while traces_deduced:
		traces_deduced = 0
		for y, row in enumerate(g):
			for x, col in enumerate(row):
				if col[0] == ".":
					if (g[y-1][x] not in [".", "|", "F", "7"] and g[y][x-1] not in [".", "-", "L", "F"]) or (g[y][x+1] in ["J", "-", "7"] and g[y+1][x] in ["J", "|", "L"]):
						g[y][x] = "F"
						traces_deduced += 1
					elif (g[y-1][x] not in [".", "|", "F", "7"] and g[y][x+1] not in [".", "-", "7", "J"]) or (g[y][x-1] in ["F", "-", "L"] and g[y+1][x] in ["J", "|", "L"]):
						g[y][x] = "7"
						traces_deduced += 1
					elif (g[y+1][x] not in [".", "|", "J", "L"] and g[y][x-1] not in [".", "-", "L", "F"]) or (g[y-1][x] in ["F", "|", "7"] and g[y][x+1] in ["J", "-", "7"]):
						g[y][x] = "L"
						traces_deduced += 1
					elif (g[y][x+1] not in [".", "-", "7", "J"] and g[y+1][x] not in [".", "|", "J", "L"]) or (g[y-1][x] in ["F", "|", "7"] and g[y][x-1] in ["F", "-", "L"]):
						g[y][x] = "J"
						traces_deduced += 1
					elif (g[y][x+1] in ["7", "-", "J"] and g[y][x-1] in ["F", "-", "L"]) or (g[y-1][x] in ["-", "#", "L", "J"] and g[y+1][x] in ["-", "#", "F", "7"]):
						g[y][x] = "-"
						traces_deduced += 1
					elif (g[y-1][x] in ["7", "|", "F"] and g[y+1][x] in ["J", "|", "L"]) or (g[y][x+1] in ["|", "#", "L", "F"] and g[y][x-1] in ["|", "#", "J", "7"]):
						g[y][x] = "|"
						traces_deduced += 1


def calculate_print_time(g):
	return sum(PRINT_TIMES[g[y][x]] * (1 + (PRINT_TIMES["rf"]*(y-1)) + PRINT_TIMES["cf"]*(x-1)) for y, row in enumerate(g) for x, col in enumerate(row))


def part_two(d):
	print("After corrupt:", sum(1 for x in d["g"] for y in x if y[0] == "."))
	g = Grid(values=d["g"])
	g.set_neighbors_for_all()
	start = g.get_point(1, 1)
	start.visited = True
	curr_path = deque([start])
	visited = set()
	hamiltonian_cycle = traverse(g, start, d["v"])
	# hamiltonian_cycle = build_and_traverse(g, start, d["v"], curr_path, visited)
	print(hamiltonian_cycle)
	return


def traverse(g, start, total_vertices):
	q = deque([(start, [start], {start})])
	while q:
		current, path, visited = q.pop()

		if len(visited) == total_vertices:
			return path + [start]

		for neighbor in get_neighbors(g, current):
			if neighbor not in visited:
				q.append((neighbor, path + [neighbor], visited | {neighbor}))
	return None


def build_and_traverse(g, curr_node, total_vertices, curr_path, visited):
	if len(curr_path) == total_vertices:
		return curr_path

	for neighbor in get_neighbors(g, curr_node):
		if neighbor not in visited:
			visited.add(neighbor)
			curr_path.append(neighbor)
			result = build_and_traverse(g, neighbor, total_vertices, curr_path, visited)
			if result:
				return result

			curr_path.pop()
			visited.remove(neighbor)
	return None


def get_neighbors(g, p):
	if p.value == ".":
		return [x for x in g.get_neighbors(p) if x.value != "#"]
	if p.value == "-":
		return [p.get_west_neighbor(), p.get_east_neighbor()]
	if p.value == "|":
		return [p.get_north_neighbor(), p.get_south_neighbor()]
	if p.value == "F":
		return [p.get_east_neighbor(), p.get_south_neighbor()]
	if p.value == "J":
		return [p.get_west_neighbor(), p.get_north_neighbor()]
	if p.value == "L":
		return [p.get_north_neighbor(), p.get_east_neighbor()]
	if p.value == "7":
		return [p.get_west_neighbor(), p.get_south_neighbor()]
	return []


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
