import unittest

from day7.main import part_one, part_two, get_data


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day7/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		self.assertEqual(123, part_one({'p1': 0, 'd':["123 -> a"]}))
		self.assertEqual(507, part_one(get_data(self.sample_file)))

	def test_part_two(self):
		d = get_data(self.sample_file)
		d['p1'] = part_one(d)
		self.assertEqual(507, part_two(d))
