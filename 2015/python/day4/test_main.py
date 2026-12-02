import unittest

from day4.main import part_one, part_two, get_data


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day4/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		self.assertEqual(609043, part_one("abcdef"))
		self.assertEqual(1048970, part_one("pqrstuv"))
		self.assertEqual(1048970, part_one(get_data(self.sample_file)))

	def test_part_two(self):
		self.assertEqual(5714438, part_two("pqrstuv"))
