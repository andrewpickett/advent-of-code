from collections import deque

from utils.timers import run_with_timer, get_data_with_timer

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

NEIGHBORS = {
	".": {(0, 1): ["F", "J", "L", "7", "-", "|"], (1, 0): ["F", "J", "L", "7", "-", "|"], (0, -1): ["F", "J", "L", "7", "-", "|"], (-1, 0): ["F", "J", "L", "7", "-", "|"]},
	"-": {(0, -1): ["F", "-", "L"], (0, 1): ["J", "-", "7"]},
	"|": {(-1, 0): ["F", "|", "7"], (1, 0): ["J", "|", "L"]},
	"F": {(1, 0): ["J", "|", "L"], (0, 1): ["J", "-", "7"]},
	"J": {(-1, 0): ["F", "|", "7"], (0, -1): ["F", "-", "L"]},
	"L": {(-1, 0): ["F", "|", "7"], (0, 1): ["J", "-", "7"]},
	"7": {(0, -1): ["F", "-", "L"], (1, 0): ["J", "|", "L"]}
}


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
	return {"g": rows, "v": v}


def part_one(d):
	return calculate_print_time([(y, x, val) for y, row in enumerate(deduce_traces(d["g"])) for x, val in enumerate(row)])


def part_two(d):
	return calculate_print_time(traverse(d["g"], (1, 1, d["g"][1][1]), d["v"]))


def deduce_traces(g):
	traces_deduced = True
	while traces_deduced:
		traces_deduced = False
		for y, row in enumerate(g):
			for x, col in enumerate(row):
				if col[0] == ".":
					if (g[y-1][x] not in [".", "|", "F", "7"] and g[y][x-1] not in [".", "-", "L", "F"]) or (g[y][x+1] in ["J", "-", "7"] and g[y+1][x] in ["J", "|", "L"]):
						g[y][x] = "F"
						traces_deduced = True
					elif (g[y-1][x] not in [".", "|", "F", "7"] and g[y][x+1] not in [".", "-", "7", "J"]) or (g[y][x-1] in ["F", "-", "L"] and g[y+1][x] in ["J", "|", "L"]):
						g[y][x] = "7"
						traces_deduced = True
					elif (g[y+1][x] not in [".", "|", "J", "L"] and g[y][x-1] not in [".", "-", "L", "F"]) or (g[y-1][x] in ["F", "|", "7"] and g[y][x+1] in ["J", "-", "7"]):
						g[y][x] = "L"
						traces_deduced = True
					elif (g[y][x+1] not in [".", "-", "7", "J"] and g[y+1][x] not in [".", "|", "J", "L"]) or (g[y-1][x] in ["F", "|", "7"] and g[y][x-1] in ["F", "-", "L"]):
						g[y][x] = "J"
						traces_deduced = True
					elif (g[y][x+1] in ["7", "-", "J"] and g[y][x-1] in ["F", "-", "L"]) or (g[y-1][x] in ["-", "#", "L", "J"] and g[y+1][x] in ["-", "#", "F", "7"]):
						g[y][x] = "-"
						traces_deduced = True
					elif (g[y-1][x] in ["7", "|", "F"] and g[y+1][x] in ["J", "|", "L"]) or (g[y][x+1] in ["|", "#", "L", "F"] and g[y][x-1] in ["|", "#", "J", "7"]):
						g[y][x] = "|"
						traces_deduced = True
	return g


def calculate_print_time(g):
	return sum(PRINT_TIMES[x[2]] * (1 + (PRINT_TIMES["rf"]*(x[0]-1)) + PRINT_TIMES["cf"]*(x[1]-1)) for x in g)


def traverse(g, start, total_vertices):
	q = deque([(start, [start], {(start[0], start[1])})])
	while q:
		current, path, visited = q.pop()
		if len(visited) == total_vertices:
			return path
		neighbors = get_neighbors(g, current, visited)
		for neighbor in neighbors:
			if (neighbor[0], neighbor[1]) not in visited:
				q.append((neighbor, path + [neighbor], visited | {(neighbor[0], neighbor[1])}))
	return []


def get_neighbors(g, current, visited):
	ret = []
	for k, v in NEIGHBORS[current[2]].items():
		if (current[0] + k[0], current[1] + k[1]) not in visited:
			if g[current[0] + k[0]][current[1] + k[1]] == ".":
				for p in v:
					ret.append((current[0]+k[0], current[1]+k[1], p))
			elif g[current[0] + k[0]][current[1] + k[1]] != "#":
				ret.append((current[0]+k[0], current[1]+k[1], g[current[0]+k[0]][current[1]+k[1]]))
	return ret


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
