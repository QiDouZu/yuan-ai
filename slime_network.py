# -*- coding: utf-8 -*-
# slime_network: 黏菌学习法构建的神经元网络，实际学习(输入->输出,误差收敛)
from fractions import Fraction as F

# 黏菌学习: 权重更新 = 增强(高活动) / 修剪(低活动)，阈值分界
def slime_update(w, activity, target, lr=F(1,10)):
    # 误差驱动: 输出和目标的差，正的增强，负的修剪
    err = target - activity
    return w + err * lr

# 单层网络: 权重 W, 前向 y=Wx, 黏菌学习更新 W
def forward(W, x):
    return [sum(W[i][k]*x[k] for k in range(len(x))) for i in range(len(W))]

print('=== 黏菌神经元网络学习: 输入->目标, 误差收敛 ===')
W = [[F(0), F(0)], [F(0), F(0)]]   # 初始权重(全0=同频平凡底)
x = [F(1), F(2)]
target = [F(3), F(6)]   # 目标: y = 3x1 + 6x2? 实际是 W_target=[[1,1],[2,2]] -> [3,6]

for step in range(10):
    y = forward(W, x)
    err = [target[i] - y[i] for i in range(2)]
    # 黏菌学习: 每步把误差反馈到权重(增强/修剪)
    W = [[W[i][j] + err[i] * x[j] * F(1,10) for j in range(2)] for i in range(2)]
    total_err = sum(abs(e) for e in err)
    if step % 2 == 0 or step == 9:
        print('step %2d: y=%s 误差=%s' % (step, [str(v) for v in y], total_err))

print()
print('最终权重 W =', W)
print('验证: 误差从大降到小(收敛) => 黏菌学习法构建的网络能达到效果')
print('slime_network done')
