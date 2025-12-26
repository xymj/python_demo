import torch

# 创建一个标量张量
scalar_tensor = torch.tensor(42)
print("Scalar Tensor:", scalar_tensor)
print("Scalar Tensor:", scalar_tensor.shape)

# 创建一个一维张量（向量）
vector_tensor = torch.tensor([1, 2, 3])
print("Vector Tensor:", vector_tensor)
print("Vector Tensor:", vector_tensor.shape)

# 创建一个二维张量（矩阵）
matrix_tensor = torch.tensor([[4, 5, 8], [6, 7,9]])
print("Matrix Tensor:", matrix_tensor)
print("Matrix Tensor:", matrix_tensor.shape)

# 创建一个随机初始化的三维张量
random_tensor = torch.rand(2, 3, 4)
print("Random Tensor:", random_tensor)
print("Random Tensor:", random_tensor.shape)

# 创建一个随机初始化的4维张量
random_tensor = torch.rand(2, 3, 4, 5)
print("Random 4 Tensor:", random_tensor)
print("Random 4 Tensor:", random_tensor.shape)

# 创建一个2x2的二维张量，所有元素初始化为1
two_dim_tensor = torch.ones(2, 2)
print("two_dim_tensor: " + str(two_dim_tensor))
print("two_dim_tensor: " + str(two_dim_tensor.shape))

# 创建一个3x3x3的三维张量，所有元素初始化为1
three_dim_tensor = torch.ones(3, 3, 3)
print(three_dim_tensor)
print(three_dim_tensor.shape)
# print(three_dim_tensor.t().shape)  #RuntimeError: t() expects a tensor with <= 2 dimensions, but self is 3D

# 张量的加法
sum_tensor = matrix_tensor + matrix_tensor
print("Sum of Tensors:", sum_tensor)
print("Sum of Tensors:", sum_tensor.shape)

# 张量的乘法（逐元素乘法）
mul_tensor = matrix_tensor * matrix_tensor
print("Element-wise Multiplication:", mul_tensor)
print("Element-wise Multiplication:", mul_tensor.shape)

# 转置张量
transpose_tensor = matrix_tensor.t()
print("Transposed Tensor:", transpose_tensor)
print("Transposed Tensor:", transpose_tensor.shape)

# 获取张量的形状
shape = random_tensor.shape
print("Shape of Random Tensor:", shape)

# 求张量的平均值
mean_value = random_tensor.mean()
print("Mean Value of Random Tensor:", mean_value)





print("********* 0 维张量称为标量 (scalar)、1 维张量称为向量 (vector)、2 维张量称为矩阵 (matrix)*************")
empty = torch.empty(2, 3)
print("empty", empty)
rand = torch.rand(2, 3)
print("rand:", rand)
randn = torch.randn(2, 3)
print("randn:", randn)
zeros_long = torch.zeros(2, 3, dtype=torch.long)
print("zeros_long:", zeros_long)
zeros_double = torch.zeros(2, 3, dtype=torch.double)
print("zeros_double:", zeros_double)
arange = torch.arange(10)
print("arange:", arange)

print("*********可以通过 torch.tensor() 或者 torch.from_numpy() 基于已有的数组或 Numpy 数组创建张量*************")
array = [[1.0, 3.8, 2.1], [8.6, 4.0, 2.4]]
tensor_array = torch.tensor(array)
print("tensor_array:", tensor_array)
print("tensor_array.shape:", tensor_array.shape)
print("tensor_array.size:", tensor_array.size())
print("tensor_array.size(0):", tensor_array.size(0))
print("tensor_array.size(1):", tensor_array.size(1))
print("tensor_array.size(-1):", tensor_array.size(-1))

import numpy as np
array = np.array([[1.0, 3.8, 2.1], [8.6, 4.0, 2.4]])
from_numpy = torch.from_numpy(array)
print("from_numpy:", from_numpy)
print("from_numpy.shape:", from_numpy.shape)
print("from_numpy.size:", from_numpy.size())
print("from_numpy.size(0):", from_numpy.size(0))
print("from_numpy.size(1):", from_numpy.size(1))
print("from_numpy.size(-1):", from_numpy.size(-1))

print("********上面这些方式创建的张量会存储在内存中并使用 CPU 进行计算，如果想要调用 GPU 计算，需要直接在 GPU 中创建张量或者将张量送入到 GPU 中：*************")
# torch_rand_cuda = torch.rand(2, 3).cuda() # AssertionError: Torch not compiled with CUDA enabled
# print("torch_rand_cuda:", torch_rand_cuda)
# print("torch_rand_cuda.shape:", torch_rand_cuda.shape)
# print("torch_rand_cuda.size:", torch_rand_cuda.size())

# torch_rand = torch.rand(2, 3, device="cuda") #AssertionError: Torch not compiled with CUDA enabled

# torch_rand_to = torch.rand(2, 3).to("cuda")  #AssertionError: Torch not compiled with CUDA enabled
# 常会将编码后的文本张量通过 to(device) 送入到指定的 GPU 或 CPU 中
torch_rand_to_cpu = torch.rand(2, 3).to("cpu")
print("torch_rand_to_cpu:", torch_rand_to_cpu)
print("torch_rand_to_cpu.shape:", torch_rand_to_cpu.shape)
print("torch_rand_to_cpu.size:", torch_rand_to_cpu.size())





print("******** argmax(dim=-1) 是 PyTorch 张量的一个方法，用于找到指定维度上元素的最大值的索引*************")
# argmax(dim=-1) 是 PyTorch 张量的一个方法，用于找到指定维度上元素的最大值的索引。
# dim 参数指定了要查找最大值的轴或维度。
# -1 表示沿最后一个维度查找。在深度学习中的应用场景，如分类任务中，如果张量的最后一维代表各个类别的概率分布，那么 argmax(dim=-1) 就会返回每个样本预测为概率最高的类别的索引。
# 例如，假设有一个张量 pred 的形状是 (batch_size, num_classes)，执行 pred.argmax(dim=-1) 后将得到形状为 (batch_size,) 的张量，其中每个元素都是对应的样本预测的类别索引。
A = torch.rand(2,3,4)
print(A)
print(A.shape)
print(A.argmax(dim=-1))
print(A.argmax(dim=0))
print(A.argmax(dim=1))
print(A.argmax(dim=2))