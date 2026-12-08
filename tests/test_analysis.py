"""Run python -m unittest discover -s tests from repository root."""
import unittest, json, ast, pathlib, re, unicodedata
import numpy as np
import pandas as pd
import jiwer

# Load actual notebook functions rather than duplicating implementation.
nb=json.loads((pathlib.Path(__file__).resolve().parents[1]/'accent_whisper_evaluation.ipynb').read_text())
for cell in nb['cells']:
    if cell['cell_type']!='code': continue
    src=''.join(cell['source'])
    if any(line.lstrip().startswith('%') for line in src.splitlines()): continue
    for node in ast.parse(src).body:
        if isinstance(node,ast.FunctionDef) and node.name in {'normalize','score_pair','summarize_groups'}:
            exec(compile(ast.Module(body=[node],type_ignores=[]),'<notebook>','exec'))

class MetricsTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalize(" HELLO,  it’s fine! "),"hello it's fine")
    def test_number_format(self):
        self.assertEqual(normalize("5 bags and 6 spoons"), "five bags and six spoons")
        self.assertEqual(score_pair("five bags", "5 bags")["wer"], 0)
        self.assertEqual(score_pair("five bags", "5 bags")["cer"], 0)
    def test_metrics(self):
        for ref,hyp,w,c in [('a b','a b',0,0),('a b','',1,1),('a b','a',.5,.5),('a','a b c',2,2),('a b','a c',.5,.5)]:
            with self.subTest(ref=ref,hyp=hyp):
                result=score_pair(ref,hyp)
                self.assertAlmostEqual(result['wer'],w)
                self.assertAlmostEqual(result['cer'],c)
    def test_summary(self):
        rows=[]
        for g,h in [('english','a b'),('english','a'),('spanish','a c'),('spanish','')]:
            rows.append(dict(l1=g,**score_pair('a b',h)))
        s=summarize_groups(pd.DataFrame(rows),['english','spanish'],42,100)
        self.assertEqual(s.n.tolist(),[2,2])
        self.assertEqual(s.wer_pct.tolist(),[25,75])
        self.assertEqual(s.wer_gap_vs_english_pp.tolist(),[0,50])
        self.assertTrue((s.wer_low_pct<=s.wer_high_pct).all())
