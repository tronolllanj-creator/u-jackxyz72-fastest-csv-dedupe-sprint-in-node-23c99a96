import os
import sys

NODE_CODE = r'''import {readFileSync, writeFileSync, mkdirSync} from 'fs';
import {dirname} from 'path';

const input = process.argv[2];
const output = process.argv[3] ?? input.replace('/input/', '/output/').replace('.in', '.out');

const raw = readFileSync(input, 'latin1');
const lines = raw.split('\n');
if (lines[lines.length - 1] === '') lines.pop();

mkdirSync(dirname(output), {recursive: true});

if (!lines.length) {
  writeFileSync(output, '', 'latin1');
} else {
  const seen = new Set([lines[0]]);
  const out = [lines[0]];
  for (let i = 1; i < lines.length; i++) {
    let row = lines[i];
    if (row.endsWith('\r')) row = row.slice(0, -1);
    if (!seen.has(row)) { seen.add(row); out.push(row); }
  }
  writeFileSync(output, out.join('\n') + '\n', 'latin1');
}
'''

assert 1 <= len(NODE_CODE) <= 1000 and NODE_CODE.strip()

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)
output_path = output_dir + os.sep + 'entry.txt'

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(NODE_CODE)

print(f'Wrote {len(NODE_CODE)} bytes to {output_path}')
