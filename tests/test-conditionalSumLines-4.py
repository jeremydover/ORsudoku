import unittest
import ORsudoku
  
class TestPuzzle(unittest.TestCase):
	# Puzzle: Twin Detector Sudoku
	# Author: Bill Murphy
	# Link: https://www.gmpuzzles.com/blog/2026/02/twin-detector-sudoku-by-bill-murphy/
	# Constraints tested: setGivenArray, setConditionalSumLine
	
	def test_puzzle(self):
		p = ORsudoku.sudoku(3)
		p.setGivenArray([232,259,263,388,424,549,562,685,727,846,854,879])
	
		p.setConditionalSumLine([14],p.getCellVar(1,2),[['All']],[('SumReached',p.getCellVar(1,2))])
		p.setConditionalSumLine([34,45,56,67,78,89],p.getCellVar(1,2),[['All']],[('SumReached',p.getCellVar(1,2))])
		p.setConditionalSumLine([17],p.getCellVar(1,5),[['All']],[('SumReached',p.getCellVar(1,5))])
		p.setConditionalSumLine([28,18],p.getCellVar(2,7),[['All']],[('SumReached',p.getCellVar(2,7))])
		p.setConditionalSumLine([49],p.getCellVar(2,7),[['All']],[('SumReached',p.getCellVar(2,7))])
		p.setConditionalSumLine([31],p.getCellVar(3,1),[['All']],[('SumReached',p.getCellVar(3,1))])
		p.setConditionalSumLine([32,22,12],p.getCellVar(3,1),[['All']],[('SumReached',p.getCellVar(3,1))])
		p.setConditionalSumLine([53,64,75,86,97],p.getCellVar(3,1),[['All']],[('SumReached',p.getCellVar(3,1))])
		p.setConditionalSumLine([67,66,65,64,63,62,61],p.getCellVar(5,7),[['All']],[('SumReached',p.getCellVar(5,7))])
		p.setConditionalSumLine([78,88,98],p.getCellVar(5,7),[['All']],[('SumReached',p.getCellVar(5,7))])
		p.setConditionalSumLine([79],p.getCellVar(5,7),[['All']],[('SumReached',p.getCellVar(5,7))])
		p.setConditionalSumLine([61],p.getCellVar(6,1),[['All']],[('SumReached',p.getCellVar(6,1))])
		p.setConditionalSumLine([82,92],p.getCellVar(6,1),[['All']],[('SumReached',p.getCellVar(6,1))])
		p.setConditionalSumLine([93],p.getCellVar(7,3),[['All']],[('SumReached',p.getCellVar(7,3))])
		p.setConditionalSumLine([76,65,54,43,32,21],p.getCellVar(7,6),[['All']],[('SumReached',p.getCellVar(7,6))])
		p.setConditionalSumLine([96],p.getCellVar(7,6),[['All']],[('SumReached',p.getCellVar(7,6))])
		
		self.assertEqual(p.countSolutions(test=True),'1:697258314812493576435167289243516798581972463769384152974831625128645937356729841','Failed Twin Detector Sudoku')
		
if __name__ == '__main__':
    unittest.main()