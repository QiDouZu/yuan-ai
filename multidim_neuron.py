# -*- coding: utf-8 -*-
# multidim_neuron: 按神经元矩阵设计多维二进制(借连接原理,不同构)
from fractions import Fraction as F

def weight_to_binary(w, bits=3):
    scaled = int(w * (2**bits - 1))
    return [(scaled >> i) & 1 for i in range(bits)]

def binary_to_weight(bits):
    total = F(0)
    for i, b in enumerate(bits):
        if b:
            total += F(1, 2**(i+1))
    return total

print('=== 神经元矩阵权重 -> 多维二进制编码 ===')
W = [[F(1,2), F(3,4)], [F(1,4), F(1,2)]]
print('权重(连续):', W)
W_bin = [[weight_to_binary(w) for w in row] for row in W]
print('二进制编码(每维2态):', W_bin)
W_dec = [[binary_to_weight(b) for b in row] for row in W_bin]
print('解码回权重:', W_dec)

print()
print('=== 分层 = 维度递推 ===')
for layer in range(1, 5):
    print('层%d: 维度%d 状态数%d' % (layer, layer, 2**layer))

print()
print('区分: 借原理(连接/分层) + 不同构(二进制 vs 突触)')
print('multidim_neuron done')
