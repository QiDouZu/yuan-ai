# -*- coding: utf-8 -*-
# slime_neuron: 黏菌学习法构建神经元(增强/修剪/阈值) + 看->复述(视觉->语言)
from fractions import Fraction as F
import hashlib

def k1(x): return hashlib.blake2b(str(x).encode(), digest_size=16).hexdigest()

# 1. 黏菌学习法构建神经元: 连接权重 = 流量(增强/修剪), 阈值=一类/二类错误
class SlimeNeuron:
    def __init__(self, n):
        self.w = [F(1,2)] * n   # 连接权重(初始同频)
        self.threshold = F(1,2)
    def learn(self, activity, lr=F(1,10)):
        # 活动高->增强(加轴), 活动低->修剪(减轴), 阈值分界=一类/二类错误
        self.w = [w + (a - self.threshold) * lr for w, a in zip(self.w, activity)]
    def read(self):
        return self.w

neuron = SlimeNeuron(2)
print('=== 1. 黏菌学习法构建神经元 ===')
print('初始连接:', neuron.read())
neuron.learn([F(1), F(0)])   # 神经元1活跃(增强), 神经元2沉默(修剪)
print('学习后: 活跃增强', neuron.read()[0], '沉默修剪', neuron.read()[1])

# 2. 看->复述: 视觉输入 -> 底座(点3/线4) -> 语言输出
def see(image):
    # 视觉解析: 点=3(离散), 线=4(连续)
    if len(image) == 1: return '3(点)'
    if len(image) == 2: return '4(线:两点耦合)'
    return 'unknown'

def retell(base):
    # 复述: 底座 -> 语言
    lang = {'3(点)': '这是一个点', '4(线:两点耦合)': '这是一条线(两个点耦合)'}
    return lang.get(base, '无法复述')

print()
print('=== 2. 看->复述(视觉->语言) ===')
for image in [[1], [1,2]]:
    base = see(image)
    lang = retell(base)
    print('看', image, '-> 底座', base, '-> 复述:', lang, '| K1=', k1((image, base, lang))[:8])

print()
print('方向: 黏菌神经元(学习) + 看(视觉->底座) + 复述(底座->语言) = 多模态起点')
print('slime_neuron done')
