"""Transient transport recovery must preserve HTTP errors and exact response bytes."""
import sys,unittest,urllib.error
from pathlib import Path
from unittest.mock import patch,MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import verify_live

class LiveTransportTests(unittest.TestCase):
 def response(self):
  manager=MagicMock();r=manager.__enter__.return_value;r.status=200;r.headers={'Content-Type':'text/html'};r.read.return_value=b'exact deployed bytes';return manager
 def run_get(self,effects):
  with patch.object(verify_live.OP,'open',side_effect=effects) as op,patch.object(verify_live.time,'sleep'):
   result=verify_live.get('https://example.com/page/')
  return result,op.call_count
 def test_recovers_transient_503(self):
  result,n=self.run_get([urllib.error.HTTPError('https://example.com',503,'temporary',{},None),self.response()]);self.assertEqual((result[0],result[1],n),(200,b'exact deployed bytes',2))
 def test_does_not_retry_real_404(self):
  result,n=self.run_get([urllib.error.HTTPError('https://example.com',404,'missing',{},None)]);self.assertEqual((result[0],n),(404,1))
 def test_exhausted_transient_error_remains_failure(self):
  result,n=self.run_get([urllib.error.HTTPError('https://example.com',503,'temporary',{},None) for _ in range(3)]);self.assertEqual((result[0],n),(503,3))
 def test_transport_timeout_recovers(self):
  result,n=self.run_get([TimeoutError(),self.response()]);self.assertEqual((result[0],n),(200,2))
 def test_success_keeps_original_bytes_without_retry(self):
  result,n=self.run_get([self.response()]);self.assertEqual((result[1],n),(b'exact deployed bytes',1))

if __name__=='__main__':unittest.main()
