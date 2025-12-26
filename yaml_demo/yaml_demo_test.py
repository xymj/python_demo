# YAML（YAML Ain't Markup Language）是一种人类可读的数据序列化格式，设计目的是为了替代XML，同时也比JSON更具表达力。在Python中，YAML常用于配置文件管理、数据持久化以及各种场景下的数据交换。
#
# YAML的特点
# 易读性：YAML语法直观，接近自然语言，适合编写和阅读配置文件。
# 灵活性：YAML支持复杂的数据结构，包括数组、字典、嵌套结构等，这使得它能够表达更为丰富的数据关系。
# 扩展性：YAML支持标签和锚点，可以引用已定义的对象，避免重复，提高代码复用率。
# Python中的YAML库
# Python社区中最流行的YAML库是PyYAML。它提供了加载和保存YAML数据的能力，使Python程序能够读写YAML格式的文件。
#
# 使用PyYAML的基本操作
# 加载YAML文件：将YAML格式的文本或文件转换成Python数据结构。
# 保存YAML文件：将Python数据结构转换成YAML格式的文本或文件。
# 示例代码


import yaml


# 保存YAML文件
data = {
    'server': {
        'host': 'localhost',
        'port': 8080,
    },
    'database': {
        'url': 'sqlite:///example.db'
    }
}

# with open('output.yaml', 'w') as file:
#     yaml.dump(data, file)
print(yaml.dump(data))

# 加载YAML文件
with open('output.yaml', 'r') as file:
    config = yaml.safe_load(file)
print(config)


# YAML在Python中的常见用途
# 配置文件：许多Python应用程序使用YAML文件来存储配置信息，因为它既容易编辑又容易解析。
# 数据交换：在微服务架构中，YAML可以用作服务间通信的数据格式。
# 测试数据：单元测试和集成测试中，YAML可以用来定义测试案例和预期结果。
# 模板引擎：一些模板引擎使用YAML来定义变量和布局结构。
# 总的来说，YAML在Python中的应用广泛，特别是在需要处理复杂数据结构和配置管理的场景下，它提供了一种简洁而强大的解决方案。