#!/usr/bin/env python3
"""Replace STUDY_OF_DAY in index.html with the data in study-of-day.json."""
import json

data = json.load(open('study-of-day.json', encoding='utf-8'))
html = open('index.html', encoding='utf-8').read()

i = html.find('var STUDY_OF_DAY = ')
assert i > 0, 'STUDY_OF_DAY not found'
j = html.find('};', i)
assert j > i, 'end of STUDY_OF_DAY not found'

new_block = 'var STUDY_OF_DAY = ' + json.dumps(data, ensure_ascii=False) + ';'
out = html[:i] + new_block + html[j + 2:]

# sanity: the new object must parse back
k = out.find('var STUDY_OF_DAY = ')
m = out.find('};', k)
json.loads(out[k + len('var STUDY_OF_DAY = '):m + 1])

open('index.html', 'w', encoding='utf-8').write(out)
print('patched index.html with', len(data), 'days')
