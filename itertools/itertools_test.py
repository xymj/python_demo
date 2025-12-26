# itertools.chain.from_iterable是Python标准库itertools模块中的一个功能，主要用于扁平化嵌套的可迭代对象。具体来说，如果你有一个二维的可迭代对象（例如列表的列表），chain.from_iterable可以帮助你将其转换为一维的可迭代对象。


import itertools

nested_list = [['a', 'b', 'c'], ['d', 'e'], ['f'],[1,2,3]]
flat_list = list(itertools.chain.from_iterable(nested_list))
print(flat_list)  # 输出: ['a', 'b', 'c', 'd', 'e', 'f']