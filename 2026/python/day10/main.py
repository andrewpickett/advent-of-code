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


def main(f="sample.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
#
# import heapq
# from collections import deque
# from math import prod
# from bisect import bisect_left
#
#
# def solve_region(lines):
# 	H, W = len(lines), len(lines[0])
# 	bit = lambda r, c: 1 << (r * W + c)
#
# 	F = robots = S = 0
# 	for r, row in enumerate(lines):
# 		for c, ch in enumerate(row):
# 			if ch != '#':
# 				F |= bit(r, c)
# 			if ch == '@':
# 				robots |= bit(r, c)
# 			elif ch == 'S':
# 				S |= bit(r, c)
#
# 	# shift to the target tile, and its inverse (assumes the region has a wall border)
# 	fwd = [lambda x: x >> W, lambda x: x << W, lambda x: x >> 1, lambda x: x << 1]
# 	back = [lambda x: x << W, lambda x: x >> W, lambda x: x << 1, lambda x: x >> 1]
# 	backF = [b(F) & F for b in back]          # tiles whose target in that direction is open
#
# 	def move(state, d):
# 		stay = state & ~backF[d]              # blocked by a crystal
# 		while True:                           # blocked by a robot that is itself staying
# 			new = state & back[d](stay) & ~stay
# 			if not new:
# 				break
# 			stay |= new
# 		return stay | fwd[d](state & ~stay)
#
# 	# D[k] = tiles within k steps of some shelter (nested masks)
# 	dist = {}
# 	q = deque()
# 	for r in range(H):
# 		for c in range(W):
# 			if S & bit(r, c):
# 				dist[(r, c)] = 0
# 				q.append((r, c))
# 	while q:
# 		r, c = q.popleft()
# 		for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
# 			n = (r + dr, c + dc)
# 			if 0 <= n[0] < H and 0 <= n[1] < W and F & bit(*n) and n not in dist:
# 				dist[n] = dist[(r, c)] + 1
# 				q.append(n)
# 	maxd = max(dist.values())
# 	D = [0] * (maxd + 1)
# 	for (r, c), k in dist.items():
# 		D[k] |= bit(r, c)
# 	for k in range(1, maxd + 1):
# 		D[k] |= D[k - 1]
#
# 	INF = float('inf')
#
# 	def h(state):
# 		if state & ~D[maxd]:
# 			return INF                        # a robot can never reach a shelter
# 		lo, hi = 0, maxd
# 		while lo < hi:                        # smallest k with state inside D[k]
# 			mid = (lo + hi) // 2
# 			if state & ~D[mid]:
# 				lo = mid + 1
# 			else:
# 				hi = mid
# 		return lo
#
# 	h0 = h(robots)
# 	if h0 == INF:
# 		raise ValueError("region unsolvable")
# 	best = {robots: 0}
# 	pq = [(h0, 0, robots)]
# 	while pq:
# 		f, g, state = heapq.heappop(pq)
# 		if best.get(state, INF) < g:
# 			continue
# 		if state & ~S == 0:                   # every robot is on a shelter
# 			return g
# 		for d in range(4):
# 			ns = move(state, d)
# 			if ns == state:
# 				continue
# 			ng = g + 1
# 			if ng < best.get(ns, INF):
# 				hn = h(ns)
# 				if hn == INF:
# 					continue
# 				best[ns] = ng
# 				heapq.heappush(pq, (ng + hn, ng, ns))
# 	raise ValueError("region unsolvable")
#
#
# def main(path="input.txt"):
# 	regions = open(path).read().strip().split("\n\n")
# 	totals = []
# 	for reg in regions:
# 		totals.append(solve_region(reg.split("\n")))
# 		print(totals[-1], flush=True)         # shows which region is slow
# 	print(prod(totals))
#
#
# main()
