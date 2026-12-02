from utils.timers import run_with_timer, get_data_with_timer
import hashlib


def get_data(f):
	return f.readline().strip()


def part_one(d):
	return find_hash(d, 5)


def part_two(d):
	return find_hash(d, 6)


def find_hash(d, num_zeroes):
	zs = "0" * num_zeroes
	i = 0
	dbytes = d.encode('utf-8')

	while True:
		h = hashlib.md5(dbytes + str(i).encode('utf-8')).hexdigest()
		if h.startswith(zs):
			break
		i += 1
	return i


def main(f="input.txt"):
	data = get_data_with_timer(get_data, f)
	run_with_timer(part_one, data)
	run_with_timer(part_two, data)


if __name__ == '__main__':
	main()

