import unittest

from day3.main import part_one, part_two, get_data
from utils.grid import Grid


def get_trees(s):
	g = Grid(values=[[y for y in x.strip()] for x in s.split("\r")])
	return [(x.col, x.row) for x in g.get_points() if x.value == "#"]


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day3/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		self.assertEqual(1, part_one({'d': get_trees("#...#\r.....\r.....\r.....\r#...#"), 'h':5}))
		self.assertEqual(1, part_one({'d': get_trees(".#..#\r.....\r.....\r.#..#\r....."), 'h':5}))
		self.assertEqual(1, part_one({'d': get_trees(".....\r.....\r.##..\r.##..\r....."), 'h':5}))
		self.assertEqual(1, part_one({'d': get_trees("#.###\r.##.#\r##.##\r.#.#.\r.##.#"), 'h':5}))
		self.assertEqual(2, part_one({'d': get_trees("#..#\r.##.\r.##.\r#..#"), 'h':4}))
		self.assertEqual(2, part_one({'d': get_trees("#...#\r.....\r..#.#\r.....\r#.#.#"), 'h':5}))
		self.assertEqual(2, part_one({'d': get_trees("#...#..\r.......\r..#...#\r.......\r#...#..\r.......\r..#...#"), 'h':7}))
		self.assertEqual(2, part_one({'d': get_trees(".##..\r.##.#\r.....\r#.##.\r..##."), 'h':5}))
		self.assertEqual(5, part_one({'d': get_trees("#.#.#\r.....\r#.#.#\r.....\r#.#.#"), 'h':5}))
		self.assertEqual(30, part_one({'d': get_trees("#####\r#####\r#####\r#####\r#####"), 'h':5}))
		self.assertEqual(91, part_one(get_data(self.sample_file)))

	def test_part_two(self):
		self.assertEqual(1, part_two({'d': get_trees("#...#\r.....\r.....\r.....\r#...#"), 'h':5}))
		self.assertEqual(1, part_two({'d': get_trees(".#...\r....#\r.....\r#....\r...#."), 'h':5}))
		self.assertEqual(1, part_two({'d': get_trees("..#..\r.....\r#...#\r.....\r..#.."), 'h':5}))
		self.assertEqual(1, part_two({'d': get_trees("....#..\r.......\r#......\r.......\r......#\r.......\r..#...."), 'h':7}))
		self.assertEqual(6, part_two({'d': get_trees("#..#..#\r.......\r.......\r#..#..#\r.......\r.......\r#..#..#"), 'h':7}))
		self.assertEqual(6, part_two({'d': get_trees("..#....\r....#..\r.#....#\r...#...\r#....#.\r..#....\r....#.."), 'h':7}))
		self.assertEqual(5, part_two({'d': get_trees("#.###\r.##.#\r##.##\r.#.#.\r.##.#"), 'h':5}))
		self.assertEqual(196, part_two(get_data(self.sample_file)))

