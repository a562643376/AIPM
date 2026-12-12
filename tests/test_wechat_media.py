"""Check migration inventory, exact media bytes, published placement, and safe unpacking."""
from pathlib import Path
import hashlib,json,re,sys,tempfile,unittest,zipfile
from bs4 import BeautifulSoup
from PIL import Image
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from fetch_wechat_media import extract_part
M=json.loads((R/'reports/wechat-media-manifest.json').read_text(encoding='utf8'))

class WeChatMediaTests(unittest.TestCase):
 def test_every_original_asset_has_valid_local_bytes_and_dimensions(self):
  self.assertEqual(len(M['assets']),2365)
  for name,record in M['assets'].items():
   with self.subTest(asset=name):
    p=R/name;self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),record['sha256'])
    with Image.open(p) as im:self.assertEqual(im.size,(record['width'],record['height']))
    self.assertEqual(hashlib.sha256((R/'dist'/name).read_bytes()).hexdigest(),record['sha256'])
 def test_every_image_is_published_in_its_original_article_order(self):
  self.assertEqual(len(M['articles']),308);self.assertEqual(sum(len(a['placements']) for a in M['articles']),4447)
  for article in M['articles']:
   with self.subTest(article=article['id']):
    slug=article['id'][8:];page=R/'dist/articles'/slug/'index.html';s=BeautifulSoup(page.read_text(encoding='utf8'),'html.parser');images=s.select('.prose img');self.assertEqual([i['src'].removeprefix('../../') for i in images],article['placements'])
    data=json.loads((R/'dist/data/content'/f"{article['id']}.json").read_text(encoding='utf8'));self.assertEqual(data['body_sha256'],article['body_sha256']);self.assertTrue(data['wechat_media_restored'])
    for i in images:self.assertEqual(i.get('loading'),'lazy');self.assertGreater(int(i['width']),0);self.assertGreater(int(i['height']),0)
    for code in s.select('.prose pre,.prose code'):code.decompose()
    visible=s.select_one('.prose').get_text();self.assertNotIn('****',visible);self.assertNotIn('## 图片文字 OCR',visible)
 def test_unpack_rejects_traversal_and_wrong_hash(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);archive=root/'part.zip'
   with zipfile.ZipFile(archive,'w') as z:z.writestr('../outside.webp',b'bad')
   with self.assertRaises(ValueError):extract_part(archive,{},root)
   name='assets/wechat/'+('a'*24)+'.webp';expected={name:{'bytes':3,'sha256':'0'*64}}
   with zipfile.ZipFile(archive,'w') as z:z.writestr(name,b'bad')
   with self.assertRaises(ValueError):extract_part(archive,expected,root)
   self.assertFalse((root/name).exists())

if __name__=='__main__':unittest.main()
