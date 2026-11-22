import io
bs = chr(92)
s = io.open(r'C:\MathTrans\schweitzer\生成\years\2009.tex', encoding='utf-8').read()
out = io.open(r'C:\MathTrans\schweitzer\文本\diag_out.txt', 'w', encoding='utf-8')
oldD = (bs + r'frac{\partial^k}{\partial s_1' + bs + 'cdot' + bs + 'partial s_k}' + bs + 'Bigl(d(' + bs + 'phi^{-1}(s))_' + bs + 'phi(s)(x)' + bs + 'Bigr)' + chr(10)
        + ':=d' + bs + '!' + bs + 'left(' + bs + 'frac{' + bs + 'partial^k' + bs + 'phi^{-1}(s_1,' + bs + 'dots,s_k)}' + bs + 'partial s_1' + bs + 'cdots' + bs + 'partial s_k}' + bs + 'Biggr|_{(0,' + bs + 'dots,0)}' + bs + 'Bigr)_x.')
out.write('oldD in s: %s\n' % (oldD in s))
i = s.find(bs + r'frac{\partial^k}{')
out.write('find i: %d\n' % i)
if i >= 0:
    seg = s[i:i+len(oldD)]
    diffpos = -1
    for k in range(min(len(seg), len(oldD))):
        if seg[k] != oldD[k]:
            diffpos = k
            break
    out.write('first diff at %d\n' % diffpos)
    if diffpos >= 0:
        out.write('seg around: %r\n' % seg[max(0,diffpos-15):diffpos+15])
        out.write('oldD around: %r\n' % oldD[max(0,diffpos-15):diffpos+15])
out.close()
