from utils.timers import run_with_timer, get_data_with_timer

def get_data(f):
	return [x.strip() for x in f.readlines()]


def part_one(d):
	accumulator = 412
	for instruction in d:
		accumulator2 = run_instruction(accumulator, instruction)
		print(instruction[:5] + instruction[5:].replace("acc", str(accumulator)), "=", accumulator2)
		accumulator = accumulator2
	return accumulator


def part_two(d):
	accumulators = {2026}
	print(d[::-1])
	for instruction in d[::-1]:
		new_accumulators = set()
		ops = instruction.split(" ")
		for accumulator in accumulators:
			if len(ops) == 5:
				if ops[2] == "acc":
					new_accumulators.add(accumulator - int(ops[4]))
				else:
					new_accumulators.add(int(ops[2]) - accumulator)
			elif len(ops) == 9:
				if ops[7] == ">":
					if ops[2] == "acc":
						tmp = accumulator - int(ops[4])
						if tmp > int(ops[8]):
							new_accumulators.add(tmp)
						if accumulator <= int(ops[8]):
							new_accumulators.add(accumulator)
					elif ops[4] == "acc":
						tmp = int(ops[2]) - accumulator
						if tmp > int(ops[8]):
							new_accumulators.add(tmp)
						if accumulator <= int(ops[8]):
							new_accumulators.add(accumulator)
				if ops[7] == "<":
					if ops[2] == "acc":
						tmp = accumulator - int(ops[4])
						if tmp < int(ops[8]):
							new_accumulators.add(tmp)
						if accumulator >= int(ops[8]):
							new_accumulators.add(accumulator)
					elif ops[4] == "acc":
						tmp = int(ops[2]) - accumulator
						if tmp < int(ops[8]):
							new_accumulators.add(tmp)
						if accumulator >= int(ops[8]):
							new_accumulators.add(accumulator)
		accumulators = sorted(new_accumulators)
		print(instruction, "----", len(accumulators), "----", accumulators)
	return len(accumulators)

# def part_two(d):
# 	accumulators = {2026}
# 	print(d[::-1])
# 	accumulator_count = 1
# 	for instruction in d[::-1]:
# 		new_accumulators = set()
# 		ops = instruction.split(" ")
# 		for accumulator in accumulators:
# 			if len(ops) == 5:
# 				accumulator_count += 1
# 			elif len(ops) == 9:
# 				if ops[7] == ">":
# 					if ops[2] == "acc":
# 						tmp = accumulator - int(ops[4])
# 						if tmp > int(ops[8]):
# 							new_accumulators.add(tmp)
# 						if accumulator <= int(ops[8]):
# 							new_accumulators.add(accumulator)
# 					elif ops[4] == "acc":
# 						tmp = int(ops[2]) - accumulator
# 						if tmp > int(ops[8]):
# 							new_accumulators.add(tmp)
# 						if accumulator <= int(ops[8]):
# 							new_accumulators.add(accumulator)
# 				if ops[7] == "<":
# 					if ops[2] == "acc":
# 						tmp = accumulator - int(ops[4])
# 						if tmp < int(ops[8]):
# 							new_accumulators.add(tmp)
# 						if accumulator >= int(ops[8]):
# 							new_accumulators.add(accumulator)
# 					elif ops[4] == "acc":
# 						tmp = int(ops[2]) - accumulator
# 						if tmp < int(ops[8]):
# 							new_accumulators.add(tmp)
# 						if accumulator >= int(ops[8]):
# 							new_accumulators.add(accumulator)
# 		accumulators = sorted(new_accumulators)
# 		print(instruction)
# 	return len(accumulators)


def run_instruction(accumulator, instruction):
	ops = instruction.split(" ")
	if len(ops) == 5:
		if ops[2] == "acc":
			accumulator += int(ops[4])
		else:
			accumulator = int(ops[2]) - accumulator
	elif len(ops) == 9:
		if ops[7] == ">":
			if ops[2] == "acc" and accumulator > int(ops[8]):
				accumulator += int(ops[4])
			elif ops[4] == "acc" and accumulator > int(ops[8]):
				accumulator = int(ops[2]) - accumulator
		elif ops[7] == "<":
			if ops[2] == "acc" and accumulator < int(ops[8]):
				accumulator += int(ops[4])
			elif ops[4] == "acc" and accumulator < int(ops[8]):
				accumulator = int(ops[2]) - accumulator
	return accumulator


def main(f="sample.txt"):
	data = get_data_with_timer(get_data, f)
	# run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()

#
# import re
#
# INF = 10**30  # stands in for +/- infinity
#
# def clip(intervals, lo, hi):
# 	out = []
# 	for a, b in intervals:
# 		a, b = max(a, lo), min(b, hi)
# 		if a <= b:
# 			out.append((a, b))
# 	return out
#
# def merge(intervals):
# 	intervals.sort()
# 	out = []
# 	for a, b in intervals:
# 		if out and a <= out[-1][1] + 1:
# 			out[-1] = (out[-1][0], max(out[-1][1], b))
# 		else:
# 			out.append((a, b))
# 	return out
#
# def parse(path):
# 	pat = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")
# 	prog = []
# 	for line in open(path):
# 		line = line.strip()
# 		if not line:
# 			continue
# 		m = pat.fullmatch(line)
# 		if m is None:
# 			raise ValueError(f"unparsed: {line!r}")
# 		add, sub, op, y = m.groups()
# 		prog.append((
# 			"add" if add is not None else "sub",
# 			int(add if add is not None else sub),
# 			op,
# 			int(y) if y is not None else None,
# 		))
# 	return prog
#
# def count_inputs(prog, target=2026):
# 	T = [(target, target)]
# 	for kind, X, op, Y in reversed(prog):
# 		# values of acc before the instruction that map into T if the instruction runs
# 		if kind == "add":                       # a + X = t  ->  a = t - X
# 			pre = [(a - X, b - X) for a, b in T]
# 		else:                                   # X - a = t  ->  a = X - t
# 			pre = [(X - b, X - a) for a, b in T]
#
# 		if op is None:
# 			T = merge(pre)
# 			continue
#
# 		if op == "<":
# 			run_lo, run_hi = -INF, Y - 1        # instruction runs when a < Y
# 			skip_lo, skip_hi = Y, INF           # does nothing when a >= Y
# 		else:
# 			run_lo, run_hi = Y + 1, INF         # runs when a > Y
# 			skip_lo, skip_hi = -INF, Y          # does nothing when a <= Y
#
# 		T = merge(clip(pre, run_lo, run_hi) + clip(T, skip_lo, skip_hi))
# 	return sum(b - a + 1 for a, b in T)
#
# print(count_inputs(parse("input.txt")))
