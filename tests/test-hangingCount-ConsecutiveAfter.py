import unittest
import ORsudoku
  
class TestPuzzle(unittest.TestCase):
	# Puzzle: Consecutive Count Sudoku
	# Author: clover!
	# Link: https://www.gmpuzzles.com/blog/2026/03/consecutive-count-sudoku-by-clover/
	# Constraints tested: setGivenArray, setHangingCount
	
	def test_puzzle(self):
		p = ORsudoku.sudoku(3)
		p.setGivenArray([119,145,163,192,346,368,532,555,573,744,762,918,947,966,991])
	
		p.setHangingCount(1,1,p.Row,0,[['ConsecutiveAfter']],[['Last']])
		p.setHangingCount(3,1,p.Row,0,[['ConsecutiveAfter']],[['Last']])
		p.setHangingCount(5,1,p.Row,0,[['ConsecutiveAfter']],[['Last']])
		p.setHangingCount(7,1,p.Row,0,[['ConsecutiveAfter']],[['Last']])
		p.setHangingCount(9,1,p.Row,0,[['ConsecutiveAfter']],[['Last']])
		
		p.setHangingCount(1,1,p.Col,7,[['ConsecutiveAfter']],[['Last']])
		p.setHangingCount(1,5,p.Col,4,[['ConsecutiveAfter']],[['Last']])
		p.setHangingCount(1,9,p.Col,7,[['ConsecutiveAfter']],[['Last']])
		
		self.assertEqual(p.countSolutions(test=True),'1:948573162165924873273618594317269485492857316586341927631492758724185639859736241','Failed Consecutive Count Sudoku')
		
if __name__ == '__main__':
    unittest.main()