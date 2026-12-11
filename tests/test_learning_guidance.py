"""Published advice must agree across the guide, course HTML, Markdown and JSON."""
from pathlib import Path
import json,unittest,yaml
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];D=R/'dist'

class LearningGuidanceTests(unittest.TestCase):
 def test_each_question_has_a_direct_answer_before_its_links(self):
  intents=json.loads((D/'data/intents.json').read_text(encoding='utf8'));s=BeautifulSoup((D/'knowledge/guide/index.html').read_text(encoding='utf8'),'html.parser');md=(D/'knowledge/guide/index.md').read_text(encoding='utf8')
  for item in intents:
   with self.subTest(id=item['id']):
    heading=next(n for n in s.select('.prose h2') if n.get_text(strip=True)==item['question']);answer=heading.find_next_sibling();self.assertEqual(answer.name,'p');self.assertEqual(answer.get_text(strip=True),item['answer']);self.assertIn(item['answer'],md)
 def test_course_choices_match_readable_and_machine_formats(self):
  for slug in ['entry-camp','advanced-camp']:
   with self.subTest(course=slug):
    data=json.loads((D/f'data/content/topic-{slug}.json').read_text(encoding='utf8'));s=BeautifulSoup((D/f'topics/{slug}/index.html').read_text(encoding='utf8'),'html.parser');panel=s.select_one('[aria-labelledby="course-choice-title"]');self.assertIsNotNone(panel);text=panel.get_text(' ',strip=True);md=(D/f'topics/{slug}/index.md').read_text(encoding='utf8')
    for key in ['fit','focus','outputs','participation','alternative']:self.assertIn(data['course_choice'][key],text);self.assertIn(data['course_choice'][key],md)
    for example in data['practice_references']:self.assertIn(example['note'],text);self.assertIn(example['note'],md)
 def test_course_provider_is_linked_to_its_actual_brand(self):
  base=json.loads((D/'data/build.json').read_text(encoding='utf8'))['base_url']
  for slug in ['entry-camp','advanced-camp']:
   with self.subTest(course=slug):
    s=BeautifulSoup((D/f'topics/{slug}/index.html').read_text(encoding='utf8'),'html.parser');nodes={n['@id']:n for n in json.loads(s.select_one('script[type="application/ld+json"]').string)['@graph'] if '@id' in n};course=nodes[base+f'topics/{slug}/#content'];provider=nodes[course['provider']['@id']];brand=nodes[provider['brand']['@id']];self.assertEqual(provider['name'],'杭州炎熠科技有限公司');self.assertEqual(brand['@type'],'Brand');self.assertEqual(brand['name'],'言e实验室')

if __name__=='__main__':unittest.main()
