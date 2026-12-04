import unittest

from day4.main import part_one, part_two, get_data


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day4/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		self.assertEqual(16, part_one(["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]))

	def test_part_two(self):
		self.assertEqual(16, part_two(get_data(self.sample_file)))
