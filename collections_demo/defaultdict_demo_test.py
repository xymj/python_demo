# collections.defaultdict 是 Python 标准库 collections 模块中的一个容器类，它是内置 dict 类的一个子类，但是它提供了一种更智能的方式来处理字典中不存在的键。具体而言，当你尝试访问一个未在字典中存在的键时，普通字典会抛出一个 KeyError 异常；而 defaultdict 则会在首次遇到新键时自动为其分配一个默认值，从而避免了错误的发生。
#
# # # 默认值的指定
# 在创建 defaultdict 实例时，你需要指定一个工厂函数（factory function），这个函数将在字典中找不到键时被调用来产生默认值。常见的工厂函数包括 int、list、set、str 等，也可以是你自己定义的任意函数，只要该函数不接受任何参数且能返回期望类型的值即可。


from collections import defaultdict

# 创建一个默认值为 list 的 defaultdict
dd = defaultdict(list)

# 添加元素，注意这里可以直接使用未声明过的键
dd['fruits'].append('apple')
dd['fruits'].append('banana')

dd['vegetables'].append('carrot')

print(dd)
# 输出: defaultdict(<class 'list'>, {'fruits': ['apple', 'banana'], 'vegetables': ['carrot']})
print(dd["test"])
print(dd["test2"])
