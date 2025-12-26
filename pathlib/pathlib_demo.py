import pathlib

# `pathlib.Path(__file__).parent` 是 Python 中获取当前运行脚本父目录的一种方法。这里解释一下每个部分：
#
# - `__file__`: 这是一个内置的特殊变量，它会返回当前正在执行的 Python 脚本的完整路径（包括文件名）。
# - `pathlib.Path()`: 这是 Python 3.4 引入的一个模块，用于处理文件系统路径。它提供了面向对象的方法来操作路径。
# - `.parent`: 这是 `Path` 对象的一个属性，它返回路径的父路径。也就是说，如果你有一个包含多个目录的路径，`.parent` 将返回最后一个目录。
#
# 所以，当你运行 `pathlib.Path(__file__).parent` 时，你会得到当前 Python 脚本所在的目录，不包括脚本本身的名字。例如，如果当前脚本的路径是 `/home/user/my_script.py`，那么结果将是 `/home/user/`。

path = pathlib.Path(__file__)
print(f"path: {path}")
parent = pathlib.Path(__file__).parent
print(f"parent path: {parent}")
demo_dir = pathlib.Path(__file__).parent / "demos"
print(f"demo_dir path: {demo_dir}")

