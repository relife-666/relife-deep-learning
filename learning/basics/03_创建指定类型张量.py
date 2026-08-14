"""
"""

import torch

def dm01():
    """
    创建指定类型的张量
    """
    # 创建一个 float 类型的张量
    t1 = torch.tensor([1.0, 2.0, 3.0], dtype=torch.float32)
    print(f"float 类型张量:\n{t1}\n")

    # 创建一个 int 类型的张量
    t2 = torch.tensor([1, 2, 3], dtype=torch.int32)
    print(f"int 类型张量:\n{t2}\n")

    # 创建一个 bool 类型的张量
    t3 = torch.tensor([True, False, True], dtype=torch.bool)
    print(f"bool 类型张量:\n{t3}\n")

if __name__ == "__main__":
    dm01()