import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from a11ycheck import analyze_html
class T(unittest.TestCase):
 def test_good(self):self.assertEqual(analyze_html('<html lang="en"><h1>Hi</h1><img alt="x">')['score'],100)
 def test_bad(self):self.assertLess(analyze_html('<img src=x>')['score'],70)
if __name__=='__main__':unittest.main()
