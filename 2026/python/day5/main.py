import itertools
import re
from collections import deque

from utils.timers import run_with_timer, get_data_with_timer

OPERS = {
	"^bksp$": lambda x, _: x // 10, # remove a digit
	"^oct$": lambda x, _: int(str(oct(x))[2:]), # octal switch
	"^/[0-9]+$": lambda x, inst: x // int(inst[1:]), # floor division
	"^[0-9]+[-][>][0-9]+$": lambda x, inst: int(str(x).replace(inst[0:inst.index("->")], inst[inst.index("->")+2:])), # replace all digits
	"^\\*[0-9]+$": lambda x, inst: x * int(inst[1:]), # multiply by x
	"^[0-9]+$": lambda x, inst: int(str(x) + inst) if x != 0 else int(inst) # append a digit
}


def get_data(f):
	return [x.strip()[1:-1] for x in f.readline().split(" ")]


def part_one(d):
	patterns = list(itertools.product(d, repeat=1))
	patterns.extend(list(itertools.product(d, repeat=2)))
	patterns.extend(list(itertools.product(d, repeat=3)))
	return sum(set(find_3_button_values(pattern) for pattern in patterns))


def part_two(d):
	return sum(find_all_possible_values(d))


def find_3_button_values(rules):
	n = 0
	for x in rules:
		n = run_rule(n, x)
	return n


def find_all_possible_values(buttons):
	seen = {0}
	queue = deque([0])
	while queue:
		v = queue.popleft()
		for b in buttons:
			nv = run_rule(v, b)
			if nv >= 10000:
				continue
			if nv not in seen:
				seen.add(nv)
				queue.append(nv)
	return seen


def run_rule(n, rule):
	for k, oper in OPERS.items():
		if re.match(k, rule):
			return oper(n, rule)
	return n


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
