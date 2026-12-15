# from utils.timers import run_with_timer, get_data_with_timer
#
# def get_data(f):
# 	return
#
#
# def part_one(d):
# 	return
#
#
# def part_two(d):
# 	return
#
#
# def main(f="input.txt"):
# 	data = get_data_with_timer(get_data, f)
# 	run_with_timer(part_one, data)
# 	run_with_timer(part_two, data)
#
#
# if __name__ == '__main__':
# 	main()
import sys, heapq
from collections import deque

INF = float('inf')   # sides: 0=L 1=R 2=T 3=B


def parse(path):
	"""Rooms are blocks: a 'Room "X":' header, then a template grid, then a mundane grid
	(each separated by blank lines). Grid size is taken from the input (square, any size)."""
	lines = [l.strip() for l in open(path)]
	rooms, i = {}, 0
	while i < len(lines):
		if lines[i].startswith('Room "') and lines[i].endswith('":'):
			name = lines[i][6]
			i += 1
			grids = []
			while len(grids) < 2 and i < len(lines):
				if lines[i] and not lines[i].startswith('Room "'):
					g = []
					while i < len(lines) and lines[i]:
						g.append(lines[i]); i += 1
					grids.append(g)
				else:
					i += 1
			rooms[name] = (grids[0], grids[1])
		else:
			i += 1
	return rooms


def room_summary(m):
	"""Door-to-door distances inside one mundane room. A door is (side, offset along that side)."""
	n = len(m)
	doors_at = {}
	for r in range(n):
		for c in range(n):
			if m[r][c] != '.':
				continue
			if c == 0: doors_at.setdefault((r, c), []).append((0, r))
			if c == n - 1: doors_at.setdefault((r, c), []).append((1, r))
			if r == 0: doors_at.setdefault((r, c), []).append((2, c))
			if r == n - 1: doors_at.setdefault((r, c), []).append((3, c))
	D = {}
	for cell, dl in doors_at.items():
		d = {cell: 0}
		q = deque([cell])
		while q:
			r, c = q.popleft()
			for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
				nr, nc = r + dr, c + dc
				if 0 <= nr < n and 0 <= nc < n and m[nr][nc] == '.' and (nr, nc) not in d:
					d[(nr, nc)] = d[(r, c)] + 1
					q.append((nr, nc))
		for a in dl:
			lst = [(b, d[oc]) for oc, ol in doors_at.items() if oc in d for b in ol if b != a]
			if lst:
				D[a] = lst
	return D


def next_level(prev, tmpl, S, n, types):
	"""prev[t]: summary of an n x n cell block of type t (only doors that connect somewhere).
	Returns summaries of the S*n x S*n blocks made by expanding each type's template."""
	out = {}
	for t in types:
		T = tmpl[t]
		def nid(node):
			i, j, s, x = node
			if s == 0 and j == 0: return (0, i * n + x)
			if s == 1 and j == S - 1: return (1, i * n + x)
			if s == 2 and i == 0: return (2, j * n + x)
			if s == 3 and i == S - 1: return (3, j * n + x)
			return None
		def nbrs(node):
			i, j, s, x = node
			for (s2, x2), w in prev[T[i][j]].get((s, x), ()):
				yield (i, j, s2, x2), w
			if s == 0 and j > 0: v = (i, j - 1, 1, x)
			elif s == 1 and j < S - 1: v = (i, j + 1, 0, x)
			elif s == 2 and i > 0: v = (i - 1, j, 3, x)
			elif s == 3 and i < S - 1: v = (i + 1, j, 2, x)
			else: return
			if (v[2], v[3]) in prev[T[v[0]][v[1]]]:
				yield v, 1
		D = {}
		for i in range(S):
			for j in range(S):
				if i not in (0, S - 1) and j not in (0, S - 1):
					continue
				for (s, x) in prev[T[i][j]]:
					src = (i, j, s, x)
					if nid(src) is None:
						continue
					dist, h = {src: 0}, [(0, src)]
					while h:
						d, u = heapq.heappop(h)
						if dist[u] < d: continue
						for v, w in nbrs(u):
							if d + w < dist.get(v, INF):
								dist[v] = d + w
								heapq.heappush(h, (d + w, v))
					lst = [(nid(v), d) for v, d in dist.items() if v != src and nid(v) is not None]
					if lst:
						D[nid(src)] = lst
		out[t] = D
	return out


def solve(path, expansions=8, verbose=False):
	rooms = parse(path)
	S = len(next(iter(rooms.values()))[0])
	names = sorted(rooms)
	tmpl = {c: [list(row) for row in rooms[c][0]] for c in names}
	# only types reachable from T matter
	seen, stack = {'T'}, ['T']
	while stack:
		for row in tmpl[stack.pop()]:
			for ch in row:
				if ch not in seen:
					seen.add(ch); stack.append(ch)
	types = sorted(seen)
	cur = {c: room_summary(rooms[c][1]) for c in types}
	n = S                                              # cell size of the current blocks
	for k in range(expansions + 1):                    # T's template itself is the first level
		cur = next_level(cur, tmpl, S, n, types)
		n *= S
		if verbose:
			print("level", k + 1, "doors/pairs for T:", len(cur['T']), sum(len(v) for v in cur['T'].values()), file=sys.stderr)
	best = INF
	for (s, x), lst in cur['T'].items():
		if s == 0:
			for (s2, y), d in lst:
				if s2 == 1:
					best = min(best, d)
	return best


if __name__ == "__main__":
	print(solve(sys.argv[1] if len(sys.argv) > 1 else "input.txt",
					int(sys.argv[2]) if len(sys.argv) > 2 else 8, verbose=True))
