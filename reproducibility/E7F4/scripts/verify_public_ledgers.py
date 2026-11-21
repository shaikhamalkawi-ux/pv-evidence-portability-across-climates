#!/usr/bin/env python3
"""Check public E7A1/E7F4 derived ledgers (not original producer data)."""
import csv,hashlib,json,pathlib
here=pathlib.Path(__file__).resolve().parents[1]
num=list(csv.DictReader((here/'derived/e7_a1_numeric_assertions.csv').open(encoding='utf-8-sig',newline='')))
fig=list(csv.DictReader((here/'derived/e7_a1_figure_text_assertions.csv').open(encoding='utf-8-sig',newline='')))
art=list(csv.DictReader((here/'derived/e7f4_approved_figures.csv').open(encoding='utf-8-sig',newline='')))
bib=list(csv.DictReader((here/'derived/e7f4_bibliography_remapping.csv').open(encoding='utf-8-sig',newline='')))
meta=json.loads((here/'derived/e7f4_release_provenance.json').read_text(encoding='utf-8'))
num_ok=lambda v:str(v).strip().lower() in ('true','pass','1')
assert len(num)==162 and all(num_ok(x['pass']) for x in num)
assert len(fig)==49 and all(x['status']=='PASS' for x in fig)
assert len(art)==13 and all(x['status'].startswith('APPROVED KEEP') for x in art)
assert meta['derived_qa_scope']['E7F4_preserved_approved_figure_assets']==len(art)
assert all(len(x['sha256'])==64 and x['sha256']==meta['figure_sha256'][x['source_new']] for x in art)
assert len(set(x['source_new'] for x in art))==13
print('PUBLIC LEDGER CHECK PASS: 162 numeric assertions, 49 figure-text assertions, 13 figure manifest entries')
print('This only checks archived derived ledgers; it does NOT replay producer raw inputs, certify physical STOP, or revalidate 56 publisher DOIs.')
