from utils.timers import run_with_timer, get_data_with_timer


def get_data(f):
	city_map = {}
	for x in [y.strip() for y in f.readlines()]:
		city_data = x.split(' = ')

		cities = city_data[0].split(' to ')
		if cities[0] not in city_map.keys():
			city_map[cities[0]] = {}
		if cities[1] not in city_map.keys():
			city_map[cities[1]] = {}

		if cities[1] not in city_map[cities[0]].keys():
			city_map[cities[0]][cities[1]] = int(city_data[1])
		if cities[0] not in city_map[cities[1]].keys():
			city_map[cities[1]][cities[0]] = int(city_data[1])
	return city_map


def traverse_map(city_map, start_city, visited_cities, is_min):
	visited_cities.add(start_city)

	dist = float('inf') if is_min else float('-inf')
	curr_dist = 0
	for next_city in city_map[start_city]:
		if next_city not in visited_cities:
			curr_dist = city_map[start_city][next_city] + traverse_map(city_map, next_city, visited_cities, is_min)
			if (is_min and curr_dist < dist) or (not is_min and curr_dist > dist):
				dist = curr_dist
	visited_cities.remove(start_city)
	return dist if curr_dist > 0 else 0


def part_one(d):
	return min(traverse_map(d, start_city, set(), True) for start_city in d)


def part_two(d):
	return max(traverse_map(d, start_city, set(), False) for start_city in d)


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()

