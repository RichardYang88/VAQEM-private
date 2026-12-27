#!/usr/bin/env python3
"""Fix mangled A3/A5/A7 fragments in main.tex (robust, no shell escaping)."""

PATH = 'main.tex'

with open(PATH, 'r', encoding='utf-8') as f:
    lines = f.readlines()

fixed = []
for ln in lines:
    # A3: repair the mangled abstract line
    if '${1.9}$--${8.0}$' in ln:
        ln = ('configuration, with best-map gains of $1.9$--$8.0$ '
              '(up to $\\sim 8$-fold for \\texttt{dvaqem\\_linear\\_mse} '
              'on VQ-CNNI); folding with zero-noise\n')
    # A5: barren-plateau citation wording
    if 'few-shot training stays in' in ln:
        ln = ln.replace('Maps are kept shallow so that few-shot training stays in',
                        'Maps are kept shallow to avoid the barren plateau regime')
    fixed.append(ln)

# A5 second line
joined = ''.join(fixed)
joined = joined.replace(
    'the trainable regime~\\cite{mcclean2018barren}.',
    'described in Ref.~\\cite{mcclean2018barren}.'
)

with open(PATH, 'w', encoding='utf-8') as f:
    f.write(joined)

# report
for i, ln in enumerate(joined.splitlines(), 1):
    if ('1.9' in ln and '8.0' in ln) or 'barren plateau' in ln or 'dagger' in ln:
        print(i, ':', ln[:120])

