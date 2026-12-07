import unittest

from day6.main import part_one, part_two, get_data


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day6/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		d = get_data(self.sample_file)
		d["offsets"] = [(11,20), (10,22), (12,20)]
		d["target"] = 7
		self.assertEqual(6, part_one(d))

	def test_part_two(self):
		d = get_data(self.sample_file)
		d["offsets"] = [(11,20), (10,22), (12,20)]
		d["target"] = 7
		self.assertEqual("12,22", part_two(d))
