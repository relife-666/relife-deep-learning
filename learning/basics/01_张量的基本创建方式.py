"""
张量的基本创建方式
"""
import torch

# 设置设备（GPU 优先，如果没有 GPU 则使用 CPU）
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"使用设备: {device}")


def dm01():
    """
    张量的基本创建方式
    """
    # 1. 直接创建张量并移动到 GPU
    a = torch.tensor([1, 2, 3], device=device)
    print(f"张量 a: {a}")
    print(f"张量 a 的设备: {a.device}\n")

    # 2. 创建全零张量并移动到 GPU
    b = torch.zeros((3, 3), device=device)
    print(f"张量 b:\n{b}")
    print(f"张量 b 的设备: {b.device}\n")

    # 3. 创建全一张量并移动到 GPU
    c = torch.ones((2, 3), device=device)
    print(f"张量 c:\n{c}")
    print(f"张量 c 的设备: {c.device}\n")

    # 4. 创建随机张量并移动到 GPU
    d = torch.rand((2, 3), device=device)
    print(f"张量 d:\n{d}")
    print(f"张量 d 的设备: {d.device}\n")

def dm02():

    t1 = torch.tensor([1, 2, 3], device=device)
    print(f"张量 t1: {t1},type: {type(t1)}, device: {t1.device}")

    data = [[1, 2, 3], [4, 5, 6]]
    t2 = torch.tensor(data, device=device)
    print(f"张量 t2: {t2},type: {type(t2)}, device: {t2.device}")

    t3 = torch.randint(0, 10, (2, 3), device=device)
    print(f"张量 t3: {t3},type: {type(t3)}, device: {t3.device}")

    t4 = torch.Tensor(2,3)
    print(f"张量 t4: {t4},type: {type(t4)}, device: {t4.device}")

if __name__ == "__main__":
   # dm01()
   dm02()