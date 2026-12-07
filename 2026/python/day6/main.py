import math

from utils.timers import run_with_timer, get_data_with_timer

from collections import defaultdict, deque


def get_data(f):
	m = defaultdict(set)
	for x in f.readlines():
		parts = x.split("-")
		for p in parts[1].split(","):
			m[int(parts[0].strip())].add(int(p.strip()))
			m[int(p.strip())].add(int(parts[0].strip()))
	return {"m": m, "offsets": [(47,30), (29,59), (56,35)], "target": 2026}


def part_one(d):
	corners = [k for k, v in d["m"].items() if len(v) == 2]
	key_dists = set()
	for i, x in enumerate(corners):
		n = set((k, v) for k, v in bfs(x, d["m"]).items())
		if i == 0:
			key_dists = n
		else:
			key_dists = key_dists.intersection(n)
		if len(key_dists) == 1:
			break
	return key_dists.pop()[0]


def bfs(src, m):
	dist = {src: 0}
	q = deque([src])
	while q:
		u = q.popleft()
		for v in m[u]:
			if v not in dist:
				dist[v] = (dist[u] + 1)
				q.append(v)
	return dist


def part_two(d):
	m = d["m"]
	target = d["target"]
	corners = [k for k, v in m.items() if len(v) == 2]
	size = math.isqrt(len(m))
	for corner in corners:
		full_mapping = bfs(corner, m)
		adjacents = [c for c in corners if full_mapping[c] == size - 1]

		for adjacent in adjacents:
			coords = coords_from_corners(m, corner, adjacent, size)
			o = coords[1]
			offset = (d["offsets"][0][0] - o[0], d["offsets"][0][1] - o[1])

			if all((coords[k][0] + offset[0], coords[k][1] + offset[1]) == d["offsets"][k - 1] for k in (2, 3)):
				return "{},{}".format(coords[target][0] + offset[0], coords[target][1] + offset[1])
	return None


def coords_from_corners(m, a, b, n):
	dist_from_a = bfs(a, m)
	dist_from_b = bfs(b, m)
	return {u: ((dist_from_a[u] + dist_from_b[u] - (n - 1)) // 2, (dist_from_a[u] - dist_from_b[u] + (n - 1)) // 2) for u in m}


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()
