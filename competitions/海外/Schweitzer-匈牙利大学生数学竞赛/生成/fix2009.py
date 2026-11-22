import io

bs = chr(92)
p = r'C:\MathTrans\schweitzer\生成\years\2009.tex'
s = io.open(p, encoding='utf-8').read()

# Fix D: unmatched \left( ... \Bigr) -> \right)
assert s.count(bs + 'Bigr)_x.') == 1, ('D', s.count(bs + 'Bigr)_x.'))
s = s.replace(bs + 'Bigr)_x.', bs + 'right)_x.')


def find_firstline(s, keyword):
    for ln in s.split('\n'):
        if ln.startswith(keyword):
            return ln
    raise ValueError('marker not found: ' + keyword)


def transform_block(s, marker):
    anchor = bs + '[' + '\n' + marker
    start = s.index(anchor)
    close = s.index('\n' + bs + ']', start)
    block = s[start:close + 3]
    inner = block.split('\n')
    assert inner[0].strip() == bs + '[', repr(inner[0])
    assert inner[-1].strip() == bs + ']', repr(inner[-1])
    lines = inner[1:-1]
    out = [bs + 'begin{align*}']
    for idx, ln in enumerate(lines):
        suffix = bs + bs if idx < len(lines) - 1 else ''
        if ln.startswith(':='):
            out.append('&=' + ln[2:] + suffix)
        else:
            out.append('&' + ln + suffix)
    out.append(bs + 'end{align*}')
    newblock = '\n'.join(out)
    assert s.count(block) == 1, ('blk', s.count(block))
    return s.replace(block, newblock)


mA = find_firstline(s, bs + 'frac{' + bs + 'partial^{k+l}[' + bs + 'phi(s_1')
mB = find_firstline(s, bs + 'frac{' + bs + 'partial^l}{')
mC = find_firstline(s, bs + 'frac{' + bs + 'partial^{k+l}[' + bs + 'phi,')

s = transform_block(s, mA)
s = transform_block(s, mB)
s = transform_block(s, mC)

io.open(p, 'w', encoding='utf-8').write(s)
print('done')
