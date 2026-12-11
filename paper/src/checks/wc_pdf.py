import sys, re
from pypdf import PdfReader
r=PdfReader(sys.argv[1])
n=len(r.pages); words=0; chars=0
for p in r.pages:
    t=p.extract_text() or ''
    words+=len(t.split()); chars+=len(t)
print('pages',n,'words (whitespace-separated tokens of the extracted text)',words,'characters',chars)
