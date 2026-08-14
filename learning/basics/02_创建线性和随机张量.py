"""
    演示如何创建线性和随机张量

    涉及到的函数有：
    - torch.arange(start, end, step): 创建一个线性张量，范围从 start 到 end，步长为 step
    - torch.rand(size): 创建一个随机张量，大小为 size，元素值在 [0, 1) 之间均匀分布
    - torch.randn(size): 创建一个随机张量，大小为 size，元素值服从标准正态分布（均值为 0，标准差为 1）
    - torch.randint(low, high, size): 创建一个随机整数张量，大小为 size，元素值在 [low, high) 之间均匀分布
    - torch.linspace(start, end, steps): 创建一个线性张量，范围从 start 到 end，包含 steps 个元素，元素值在 [start, end] 之间均匀分布
    - torch.random.manual_seed(seed): 设置随机数种子，以便在每次运行时生成相同的随机数序列
"""

import torch

def dm01():
    """
    创建线性张量
    """
    # 创建一个线性张量，范围从 0 到 10，步长为 1
    t1 = torch.arange(0, 10, 1)
    print(f"线性张量:\n{t1}\n")

    t2 = torch.linspace(0, 10, steps=5)
    print(f"线性张量:\n{t2}\n")

def dm02():
    """
    创建随机张量
    """
    # 设置随机数种子
    torch.random.manual_seed(42)

    # 创建一个随机张量      
    t1 = torch.rand((2, 3))
    print(f"随机张量:\n{t1}\n")

    # 创建正态分布的随机张量
    t2 = torch.randn((2, 3))
    print(f"正态分布随机张量:\n{t2}\n")

    # 创建一个随机整数张量
    t3 = torch.randint(0, 10, (2, 3))
    print(f"随机整数张量:\n{t3}\n")


if __name__ == "__main__":
    #dm01() 
    dm02()
