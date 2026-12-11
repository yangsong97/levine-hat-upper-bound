#!/usr/bin/env python3
# decimals_check.py FILE... : every "a/b = x.yyy", "a/b < x.yyy" (also "\frac{a}{b}=x.yyy", "\frac{a}{b}<x.yyy") in the files is recomputed.
#   after "=": the decimal must be the fraction rounded to nearest, down or up at its number of digits (counted by kind);
#   after "<": the decimal must be larger than the fraction and be the fraction rounded up at its number of digits.
# Prints every pair that fails ("WRONG") and the counts; exit code 1 if a pair fails.
import re, sys, math
from fractions import Fraction as F
from collections import Counter
pat = re.compile(r'(?:\\frac\{(\d+)\}\{(\d+)\}|(?<![\d.])(\d+)/(\d+))\$?\s*(=|<)\s*\$?(\d+\.\d+)')
bad = 0
for fn in sys.argv[1:]:
    txt = open(fn).read(); cnt = Counter()
    for m in pat.finditer(txt):
        a = int(m.group(1) or m.group(3)); b = int(m.group(2) or m.group(4)); sign = m.group(5); dec = m.group(6); nd = len(dec.split('.')[1]); q = F(a, b); s = 10 ** nd
        lo = F(math.floor(q * s), s); hi = F(math.ceil(q * s), s); d = F(dec)
        near = lo if q - lo < hi - q else hi
        if sign == '<':
            if d > q and d == hi: cnt['< rounded up'] += 1
            else: bad += 1; cnt['WRONG'] += 1; print('WRONG in %s: %d/%d < %s but the value is %.*f' % (fn, a, b, dec, nd + 2, float(q)))
        elif d == near and d == lo and d == hi: cnt['= exact'] += 1
        elif d == near: cnt['= nearest (%s)' % ('down' if d == lo else 'up')] += 1
        elif d == lo: cnt['= down, not nearest'] += 1
        elif d == hi: cnt['= up, not nearest'] += 1
        else: bad += 1; cnt['WRONG'] += 1; print('WRONG in %s: %d/%d = %s but the value is %.*f' % (fn, a, b, dec, nd + 2, float(q)))
    print(fn, dict(cnt))
sys.exit(1 if bad else 0)
