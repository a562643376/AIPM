import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from indexnow import diff,previous_for_base,validate_manifest
class Tests(unittest.TestCase):
 def test_delta(self):
  b='https://test.example/AIPM/';a={'base_url':b,'urls':{b+'a':'1',b+'b':'2',b+'c':'3'}};z={'base_url':b,'urls':{b+'a':'1',b+'b':'4',b+'d':'5'}};self.assertEqual(diff(a,z),{'added':[b+'d'],'changed':[b+'b'],'removed':[b+'c']})
 def test_no_changes(self):
  a={'base_url':'x','urls':{'a':'1'}};self.assertEqual(diff(a,a),{'added':[],'changed':[],'removed':[]})
 def test_initial(self):self.assertEqual(diff(None,{'base_url':'x','urls':{'a':'1'}})['added'],['a'])
 def test_reject_candidate(self):
  with self.assertRaises(ValueError):validate_manifest({'mode':'candidate','base_url':'x','urls':{}},'x')
 def test_reject_outside_base(self):
  with self.assertRaises(ValueError):validate_manifest({'mode':'release','base_url':'https://example.org/AIPM/','urls':{'https://example.org/other/':'a'*64}},'https://example.org/AIPM/')
 def test_reject_base_mismatch(self):
  with self.assertRaises(ValueError):diff({'base_url':'x','urls':{}},{'base_url':'y','urls':{}})
 def test_initial_capture_after_custom_domain_change(self):
  old_base='https://example.github.io/AIPM/'
  new_base='https://aipm.example.com/'
  old={'mode':'release','base_url':old_base,'urls':{old_base+'courses/':'a'*64}}
  self.assertIsNone(previous_for_base(old,new_base,initial=True))
  self.assertEqual(previous_for_base(old,old_base,initial=True),old)
  with self.assertRaises(ValueError):previous_for_base(old,new_base)
  with self.assertRaises(ValueError):previous_for_base({**old,'mode':'candidate'},new_base,initial=True)
if __name__=='__main__':unittest.main()
