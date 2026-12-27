import unittest
import ORsudoku

class TestCageKropki(unittest.TestCase):
	def setUp(self):
		# Unique grid: 1234 / 3412 / 2143 / 4321
		self.p = ORsudoku.sudoku(2)
		self.p.setGivenArray([111,122,133,213,231,312,321,334])
		self.solution = '1:1234341221434321'

	def test_white(self):
		self.p.setCageKropkiWhite([11,12],[13,23])  # 3 and 4
		self.assertEqual(self.p.countSolutions(test=True),self.solution)

	def test_black(self):
		self.p.setCageKropkiBlack([13,23,24],[11,12])  # 6 and 3
		self.assertEqual(self.p.countSolutions(test=True),self.solution)

	def test_white_rejects_double(self):
		self.p.setCageKropkiWhite([11,12],[13,23,24])
		self.assertEqual(self.p.countSolutions(test=True),'0:')

	def test_black_rejects_consecutive(self):
		self.p.setCageKropkiBlack([13,23],[11,12])
		self.assertEqual(self.p.countSolutions(test=True),'0:')

	def test_custom_difference_and_ratio(self):
		self.p.setKropkiDifference(3)
		self.p.setKropkiRatio(3)
		self.p.setCageKropkiWhite([13,23,24],[11,12])  # 6 and 3
		self.p.setCageKropkiBlack([11,12],['13',(1,4),24])  # 3 and 9
		self.assertEqual(self.p.countSolutions(test=True),self.solution)

	def test_no_repeats_within_a_cage(self):
		# The sums are 7 and 6, but both 11 and 23 contain a 1.
		self.p.setCageKropkiWhite([11,12,13,23],[14,24])
		self.assertEqual(self.p.countSolutions(test=True),'0:')

	def test_allow_repeats(self):
		self.p.setCageKropkiWhite([11,12,13,23],[14,24],repeating=True)
		self.assertEqual(self.p.countSolutions(test=True),self.solution)

if __name__ == '__main__':
	unittest.main()
