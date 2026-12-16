# -*- coding: utf-8 -*-
# multimodal_modules: 源滤波器 + 双眼视觉 + 记忆检索，对应切(33->4)
from fractions import Fraction as F
import hashlib

def conv(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            out[i+j] += a[i] * b[j]
    return out

print('=== 1. 源滤波器: 语音 = 源(离散) 卷积 滤波器(连续) ===')
source = [F(1), F(0), F(1)]
vocal = [F(1,2), F(1,2)]
speech = conv(source, vocal)
print('源(3离散):', source)
print('滤波器(4连续):', vocal)
print('语音(耦合):', speech)

print()
print('=== 2. 双眼视觉: 视差 -> 深度 ===')
B = F(6)
f = F(10)
def depth(d): return B * f / d
for d in [F(2), F(1), F(1,2)]:
    print('视差=%s 深度=%s' % (d, depth(d)))

print()
print('=== 3. 记忆检索: K1 哈希锚 + 多维二进制存储 ===')
mem = []
for key, content in [('cat','哺乳动物'), ('dog','哺乳动物')]:
    k1 = hashlib.blake2b((key+content).encode(), digest_size=16).hexdigest()
    mem.append({'key': key, 'K1': k1, 'content': content})
for m in mem:
    print('key=%s K1=%s content=%s' % (m['key'], m['K1'][:8], m['content']))

print('multimodal_modules done')
