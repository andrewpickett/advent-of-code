from collections import defaultdict
from fractions import Fraction

from utils.timers import run_with_timer, get_data_with_timer


def get_data(f):
	d = defaultdict(list)
	equations = [] # (coeffs {name: Fraction}, rhs_x, rhs_y)
	all_var = set()
	for x in f.readlines():
		parts = x.strip().split(' ')
		if "is at" in x:
			c = parts[3].split(',')
			d[parts[0]] = ['at', (int(c[0]), int(c[1]))]
			all_var.add(parts[0])
			equations.append(
				(
					{
						parts[0]: Fraction(1)
					},
					Fraction(int(c[0])),
					Fraction(int(c[1]))
				)
			)
		elif "from" in x:
			c = parts[2].split(',')
			d[parts[0]] = ['from', (int(c[0]), int(c[1])), parts[4]]
			all_var.add(parts[0])
			all_var.add(parts[4])
			equations.append(
				(
					{
						parts[0]: Fraction(1),
					 	parts[4]: Fraction(-1)
					},
					Fraction(int(c[0])),
					Fraction(int(c[1]))
				)
			)
		elif "is between" in x:
			d[parts[0]] = ['between', parts[3], parts[5]]
			all_var.add(parts[0])
			all_var.add(parts[3])
			all_var.add(parts[5])
			equations.append(
				(
					{
						parts[0]: Fraction(2),
						parts[3]: Fraction(-1),
						parts[5]: Fraction(-1)
					},
					Fraction(0),
					Fraction(0))
			)

	return {"d": d, "eq": equations, "vars": all_var, "target_node": "X"}


def part_one(d):
	coords = {}
	get_value(d["d"], coords, 'SHOVEL')
	return coords['SHOVEL']


def get_value(d, coords, node_name):
	if d[node_name][0] == 'at':
		coords[node_name] = d[node_name][1]
		return d[node_name][1]
	elif d[node_name][0] == 'from':
		n = coords[d[node_name][2]] if d[node_name][2] in coords else get_value(d, coords, d[node_name][2])
		coords[node_name] = (d[node_name][1][0] + n[0], d[node_name][1][1] + n[1])
		return d[node_name][1][0] + n[0], d[node_name][1][1] + n[1]
	elif d[node_name][0] == 'between':
		n1 = coords[d[node_name][1]] if d[node_name][1] in coords else get_value(d, coords, d[node_name][1])
		n2 = coords[d[node_name][2]] if d[node_name][2] in coords else get_value(d, coords, d[node_name][2])
		coords[node_name] = ((n1[0] + n2[0]) // 2, (n1[1] + n2[1]) // 2)
		return (n1[0] + n2[0]) // 2, (n1[1] + n2[1]) // 2
	return 0, 0


def part_two(d):
	equations = d["eq"]
	pivots = {}   # col -> (row, rx, ry); pivot coeff 1, fully reduced
	for c, x, y in equations:
		row = {k: v for k, v in c.items() if v != 0}
		for col in [p for p in row if p in pivots]:
			factor = row.get(col, 0)
			if factor != 0:
				pivot_row, pivot_x, pivot_y = pivots[col]
				for k, v in pivot_row.items():
					nv = row.get(k, 0) - factor * v
					if nv == 0:
						row.pop(k, None)
					else:
						row[k] = nv
				x -= factor * pivot_x
				y -= factor * pivot_y

		pc = next(iter(row))
		inv = 1 / row[pc]
		row = {k: v * inv for k, v in row.items()}
		x *= inv
		y *= inv

		# eliminate the new pivot column from existing rows
		for col, (prow, px, py) in list(pivots.items()):
			factor = prow.get(pc, 0)
			if factor == 0:
				continue
			for k, v in row.items():
				nv = prow.get(k, 0) - factor * v
				if nv == 0:
					prow.pop(k, None)
				else:
					prow[k] = nv
			pivots[col] = (prow, px - factor * x, py - factor * y)
		pivots[pc] = (row, x, y)

	if d["target_node"] in pivots:
		row, rx, ry = pivots[d["target_node"]]
		if len(row) == 1:
			return int(rx) if rx.denominator == 1 else rx, int(ry) if ry.denominator == 1 else ry
	return None


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
