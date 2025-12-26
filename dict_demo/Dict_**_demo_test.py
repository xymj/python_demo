

# 在Python中，双星号**作为一个运算符，主要在字典和函数调用上下文中起到展开字典的作用，也被称为“字典拆包”或“字典展开”。

# 字典拆包
# 当我们有两个或多个字典，并希望将它们合并为一个字典时，可以使用**运算符。需要注意的是，如果有相同的键，后面的字典中的值会覆盖前面字典中的值。
#
# 示例代码：
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
combined_dict = {**dict1, **dict2}
print(combined_dict)  # 输出: {'a': 1, 'b': 3, 'c': 4}



# 函数调用中的字典展开
# 在函数调用时，如果我们有一个字典，其中的键正好是函数所需的参数名，那么我们可以使用**运算符将字典展开为关键字参数传递给函数。
#
# 示例代码：
def greet(name, greeting='Hello'):
    print(greeting, name)

# params = {'name': 'Alice', 'greeting': 'Hi', 'age': '10'}  # 多参数报错
params = {'name': 'Alice', 'greeting': 'Hi'}
greet(**params)  # 输出: Hi Alice
# 在这个例子中，params字典被展开，其键'name'和'greeting'分别映射到greet函数的参数name和greeting。
#
# 总结来说，**运算符在Python中主要用于字典的合并和函数调用时的关键字参数展开，是一种简洁且高效的数据处理手段。


params2 = {'name': 'Alice', 'greeting': 'Hi', 'params':{'age': '10'}}
def greet2(name, greeting='Hello', params={}):
    print(greeting, name, params)
greet2(**params2)
