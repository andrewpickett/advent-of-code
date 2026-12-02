import unittest

from day2.main import part_one, part_two, get_data


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day2/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		self.assertEqual(16, part_one("obbvb"))
		self.assertEqual(11, part_one("roygbv"))
		self.assertEqual(30, part_one("vbgyor"))
		self.assertEqual(35, part_one("vvvvvv"))
		self.assertEqual(16, part_one(get_data(self.sample_file)))

	def test_part_two(self):
		self.assertEqual(33, part_two("vrvbvg"))
		self.assertEqual(55, part_two("groovyyoyo"))
		self.assertEqual(103, part_two("roygbvroygbvroygbv"))
		self.assertEqual(32, part_two(get_data(self.sample_file)))
