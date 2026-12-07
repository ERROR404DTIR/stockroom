import csv,io,unittest
from main import run
class Tests(unittest.TestCase):
 def test_sample(self):
  rows=list(csv.DictReader(io.StringIO("sku,on_hand,reorder_at,target\nPEN,4,5,20\n")))
  result=run(rows)
  assert result['total_units']==16
if __name__=="__main__": unittest.main()
