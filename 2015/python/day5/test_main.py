import unittest

from day5.main import part_one, part_two, get_data


class TestMain(unittest.TestCase):

	def setUp(self):
		self.sample_file = open("day5/sample.txt")

	def tearDown(self):
		self.sample_file.close()

	def test_part_one(self):
		self.assertEqual(1, part_one(["ugknbfddgicrmopn"]))
		self.assertEqual(1, part_one(["aaa"]))
		self.assertEqual(0, part_one(["jchzalrnumimnmhp"]))
		self.assertEqual(0, part_one(["haegwjzuvuyypxyu"]))
		self.assertEqual(0, part_one(["dvszwmarrgswjxmb"]))

	def test_part_two(self):
		self.assertEqual(1, part_two(["qjhvhtzxzqqjkmpb"]))
		self.assertEqual(1, part_two(["xxyxx"]))
		self.assertEqual(0, part_two(["uurcxstgmygtbstg"]))
		self.assertEqual(0, part_two(["ieodomkazucvgmuy"]))
		self.assertEqual(2, part_two(get_data(self.sample_file)))
