# pickle_demo.loads()是Python的pickle模块中的一个函数，用于从字节串反序列化（即载入）Python对象。pickle模块的主要目的是将任意Python对象转换为一个字节流，以便存储或在网络上传输，这一过程称为序列化；反过来，从字节流重新构建原始Python对象的过程称为反序列化。
#
# pickle_demo.loads()函数接收一个字节串作为输入，该字节串应该是在之前通过pickle.dumps()函数序列化得到的。loads()函数解析这个字节串，并重建原来的Python对象。
#

# 需要注意的是，由于pickle模块能够序列化和反序列化几乎所有的Python对象，包括复杂的数据结构和自定义类实例，因此它非常强大但也可能存在安全风险。例如，恶意构造的字节串可能会导致远程代码执行，所以在处理不可信来源的数据时要格外小心。
import pickle

# 原始的Python对象
data = {'name': 'Alice', 'age': 30}

# 序列化对象为字节串
data_bytes = pickle.dumps(data)
print(data_bytes)

# 反序列化字节串回Python对象
recovered_data = pickle.loads(data_bytes)

print(recovered_data)  # 输出: {'name': 'Alice', 'age': 30}
