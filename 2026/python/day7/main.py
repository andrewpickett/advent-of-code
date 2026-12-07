from collections import defaultdict

from utils.timers import run_with_timer, get_data_with_timer


def get_data(f):
	d = {'at': defaultdict(), 'from': defaultdict(), 'between': defaultdict()}
	for x in f.readlines():
		parts = x.strip().split(' ')
		if "is at" in x:
			c = parts[3].split(',')
			d['at'][parts[0]].append([(int(c[0]), int(c[1]))])
		elif "from" in x:
			c = parts[2].split(',')
			d['from'][parts[0]].append([(int(c[0]), int(c[1])), parts[4]])
		elif "is between" in x:
			d['between'][parts[0]].append([parts[3], parts[5]])
			# a = coords[parts[3]]
			# b = coords[parts[5]]
			# coords[parts[0]] = tuple(x - y for x, y in zip(b, a))
	return d


def part_one(d):
	# run the "ats":
	coords = {}
	success_count = 0
	for k, v in d['at'].items():
		# if x[0] == 'SHOVEL':
		# 	print("TRYING SHOVEL!! at")
		coords[k] = v[0]
		success_count = success_count + 1

	while success_count < len(d['at']) + len(d['from']) + len(d['between']):
		for k, v in d['from'].items():
			# if x[0] == 'SHOVEL':
			# 	print("TRYING SHOVEL!! from")
			if x[0] not in coords:
				print("from", x[0], x[2])
				if x[2] in coords:
					coords[x[0]] = (coords[x[2]][0] + x[1][0], coords[x[2]][1] + x[1][1])
					success_count = success_count + 1
			# else:
			# 	print("Couldn't find", x[2])
		for x in d['between']:
			# if x[0] == 'SHOVEL':
			# 	print("TRYING SHOVEL!! between")
			if x[0] not in coords:
				print("between", x[0], x[1], x[2])
				if x[1] in coords and x[2] in coords:
					coords[x[0]] = ((coords[x[1]][0] + coords[x[2]][0]) // 2, (coords[x[1]][1] + coords[x[2]][1]) // 2)
					success_count = success_count + 1
		print(coords)
	return coords['SHOVEL']


def part_two(d):
	return


def main(f="sample.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()



#
# import re
# from fractions import Fraction
#
# eqs = []  # (coeffs: {name: Fraction}, rhs_x, rhs_y)
# with open("input.txt") as f:
# 	for line in f:
# 		line = line.strip()
# 		if not line:
# 			continue
# 		m = re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line)
# 		if m:
# 			eqs.append(({m[1]: Fraction(1)}, Fraction(int(m[2])), Fraction(int(m[3]))))
# 			continue
# 		m = re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line)
# 		if m:
# 			c = {}
# 			c[m[1]] = c.get(m[1], 0) + Fraction(1)
# 			c[m[4]] = c.get(m[4], 0) - Fraction(1)
# 			eqs.append((c, Fraction(int(m[2])), Fraction(int(m[3]))))
# 			continue
# 		m = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line)
# 		if m:
# 			c = {}
# 			c[m[1]] = c.get(m[1], 0) + Fraction(2)
# 			c[m[2]] = c.get(m[2], 0) - Fraction(1)
# 			c[m[3]] = c.get(m[3], 0) - Fraction(1)
# 			eqs.append((c, Fraction(0), Fraction(0)))
# 			continue
# 		raise ValueError(f"unparsed line: {line!r}")
#
# # Sparse Gauss-Jordan. pivots[col] = (row_coeffs, rx, ry), pivot coeff = 1,
# # and no row contains another row's pivot column (fully reduced).
# pivots = {}
# for coeffs, rx, ry in eqs:
# 	row = {k: v for k, v in coeffs.items() if v != 0}
# 	# reduce by existing pivots
# 	for col in [c for c in row if c in pivots]:
# 		factor = row.get(col, 0)
# 		if factor == 0:
# 			continue
# 		prow, px, py = pivots[col]
# 		for k, v in prow.items():
# 			nv = row.get(k, 0) - factor * v
# 			if nv == 0:
# 				row.pop(k, None)
# 			else:
# 				row[k] = nv
# 		rx -= factor * px
# 		ry -= factor * py
# 	if not row:
# 		assert rx == 0 and ry == 0, "inconsistent equations"
# 		continue
# 	# choose a pivot and normalize
# 	pc = next(iter(row))
# 	inv = 1 / row[pc]
# 	row = {k: v * inv for k, v in row.items()}
# 	rx *= inv
# 	ry *= inv
# 	# eliminate the new pivot column from existing pivot rows
# 	for col, (prow, px, py) in list(pivots.items()):
# 		factor = prow.get(pc, 0)
# 		if factor == 0:
# 			continue
# 		for k, v in row.items():
# 			nv = prow.get(k, 0) - factor * v
# 			if nv == 0:
# 				prow.pop(k, None)
# 			else:
# 				prow[k] = nv
# 		pivots[col] = (prow, px - factor * rx, py - factor * ry)
# 	pivots[pc] = (row, rx, ry)
#
# def solved(name):
# 	if name not in pivots:
# 		return None
# 	row, rx, ry = pivots[name]
# 	if len(row) == 1:          # only the pivot itself remains -> fully determined
# 		return rx, ry
# 	return None
#
# names = {n for c, _, _ in eqs for n in c}
# print(sum(solved(n) is not None for n in names), "of", len(names), "determined")
#
# p = solved("X")
# if p is None:
# 	print("X is not determined by the instructions")
# else:
# 	print(f"{p[0]},{p[1]}")
