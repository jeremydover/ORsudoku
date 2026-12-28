import unittest
import ORsudoku


class TestTwinDetector(unittest.TestCase):
	def setUp(self):
		self.p = ORsudoku.sudoku(2)
		self.p.setGivenArray([111,122,133,144,213,224,231,242,
		                      312,321,334,343,414,423,432,441])

	def test_all_directions(self):
		# From R2C2 the diagonal stops after the first 4, but down needs 1+3.
		for clue in [(2,2,3,3),(2,2,3,2),(1,3,1,2),(4,2,4,3),
		             (3,3,2,3),(3,4,2,3),(3,2,2,3),(2,3,3,2)]:
			self.p.setTwinDetector(*clue)
		self.assertEqual(self.p.countSolutions(test=True),'1:1234341221434321')

	def test_cannot_skip_a_cell_or_overshoot(self):
		# Looking left from 4 the prefix sums are 3, 5 and 6. Skipping 2 would give 4.
		self.p.setTwinDetector(1,4,1,3)
		self.assertEqual(self.p.countSolutions(test=True),'0:')

	def test_requires_an_adjacent_cell_on_the_board(self):
		for clue in [(1,1,1,1),(1,1,1,3),(0,1,1,1),(4,4,5,5)]:
			with self.subTest(clue=clue), self.assertRaises(ValueError):
				self.p.setTwinDetector(*clue)
