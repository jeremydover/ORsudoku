import unittest
import ORsudoku
  
class TestPuzzle(unittest.TestCase):
	# Puzzle: Easy Peasy Sudoku Leftover (03) - Killer Skyscrapers
	# Author: Richard Stolk
	# Link: https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000RMT
	# Constraints tested: setSkyscraper, setCage
	
	def test_puzzle(self):
		p = ORsudoku.sudoku(3)
		p.setSkyscraper(1,1,p.Col,'var')
		p.setSkyscraper(1,2,p.Col,'var')
		p.setSkyscraper(1,3,p.Col,'var')
		p.setSkyscraper(1,7,p.Col,'var')
		p.setSkyscraper(1,9,p.Col,'var')
		
		p.setSkyscraper(1,9,p.Row,'var')
		p.setSkyscraper(2,9,p.Row,'var')
		p.setSkyscraper(3,9,p.Row,'var')
		p.setSkyscraper(4,9,p.Row,'var')
		p.setSkyscraper(6,9,p.Row,'var')
		p.setSkyscraper(7,9,p.Row,'var')
		
		p.setSkyscraper(9,7,p.Col,'var')
		
		p.setSkyscraper(1,1,p.Row,'var')
		p.setSkyscraper(2,1,p.Row,'var')
		p.setSkyscraper(5,1,p.Row,'var')
		p.setSkyscraper(8,1,p.Row,'var')
		p.setSkyscraper(9,1,p.Row,'var')
		
		p.setCage([(0,1),(1,0),(1,1)],13)
		p.setCage([(0,2),(1,2)],7)
		p.setCage([(0,3),(1,3)],3)
		p.setCage([(0,7),(1,7)],10)
		p.setCage([(0,9),(1,9),(1,10)],11)
		p.setCage([(2,0),(2,1),(2,2)],18)
		p.setCage([(2,9),(2,10)],4)
		p.setCage([36,46,47],14)
		p.setCage([(3,10),(4,10)],6)
		p.setCage([(5,0),(5,1),(5,2)],19)
		p.setCage([63,64,74],7)
		p.setCage([(6,10),(7,10)],6)
		p.setCage([(8,0),(9,0)],15)
		p.setCage([(9,7),(10,7)],4)
		
		self.assertEqual(p.countSolutions(test=True),'1:241567893789324561635918274317892456892645317564173928978231645123456789456789132','Failed Easy Peasy Sudoku Leftover (03) - Killer Skyscrapers')
		
if __name__ == '__main__':
    unittest.main()