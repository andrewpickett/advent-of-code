from utils.timers import run_with_timer, get_data_with_timer

import math
from collections import Counter
from heapq import nlargest, nsmallest


def get_data(f):
	return dict(Counter([int(x) for x in f.readlines()]))


def part_one(d):
	return math.prod(nlargest(3, d, key=d.get))


def part_two(d):
	return math.prod(nsmallest(3, d, key=d.get))


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
