# Pydantic 是一个 Python 库，主要用于数据声明式解析和验证。它特别适用于构建 API 的服务，能够帮助开发者轻松定义数据模型，并自动进行数据类型检查和验证，从而简化了数据处理流程。
#
# Pydantic 的核心特性：
# 数据验证：Pydantic 提供了一种简单的方式来定义数据模型，这些模型可以自动验证传入的数据是否符合预期的结构和类型。这在接收 HTTP 请求或读取配置文件时尤其有用。
#
# JSON 序列化：Pydantic 模型可以很容易地转化为 JSON 对象，反之亦然。这意味着你可以快速地将 Python 数据结构转换为 JSON 发送给前端，或者将接收到的 JSON 解析为 Python 对象。
#
# 字段注释：通过使用 Python 类型提示，Pydantic 允许你指定字段的类型和其他元数据，比如默认值、标题、描述等，这些信息可用于生成 OpenAPI 规范文档。
#
# 错误报告：当数据不符合模型定义时，Pydantic 能够提供清晰的错误消息，指出哪些字段存在问题，这有助于调试和维护。
#
# 性能优化：Pydantic 使用高性能的 CPython 扩展，因此在数据解析和验证方面表现得相当快。
#
# 集成 FastAPI：Pydantic 与 FastAPI 框架紧密集成，FastAPI 自动使用 Pydantic 进行请求体解析和响应序列化，极大地提高了开发效率。
#
# 示例代码：
# 下面是一个使用 Pydantic 定义用户模型的例子：
#
from typing import Optional, Union

from pydantic import BaseModel

class User(BaseModel):
    id: int
    username: str
    email: Optional[str] = None
    full_name: Union[str , None] = None
    disabled: Optional[bool] = None

# 创建实例
user_data = {"id": 123, "username": "john_doe", "email": "john@example.com", "age": "10", "param_dict":{"name": "John", "age":100}}
user = User(**user_data)

# 访问属性
print(user.username)  # 输出: john_doe
print(user.disabled)
#
# 在这个例子中，User 类继承自 BaseModel，并定义了一些字段。通过传递字典给 User 构造函数，Pydantic 会自动验证数据并创建一个 User 实例。
#
# 总之，Pydantic 是一个强大且灵活的库，非常适合那些需要处理大量数据的应用，尤其是 RESTful API 或者微服务架构下的应用。