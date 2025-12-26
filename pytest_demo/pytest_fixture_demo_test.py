import pytest

# @pytest.fixture 是 pytest 测试框架中一个非常强大的特性，它允许你定义一组预设条件或“设置”（setup），这些条件可以在多个测试函数之间共享和重用。fixture 函数可以看作是测试前的初始化过程，或者是测试后清理工作的封装，它们能够大大简化测试代码，提高测试效率和可维护性。
#
# fixture 的基本用途：
# 资源共享：比如数据库连接、网络资源、文件系统路径等，可以避免在每个测试函数中重复打开和关闭资源的操作。
# 状态准备：在测试之前创建特定的数据集或状态，确保每个测试都从一致的起点开始。
# 清理工作：在测试结束后执行必要的清理动作，保证测试之间的隔离性，防止副作用影响后续测试。


@pytest.fixture
def sample_data():
    """Return some sample data."""
    return [1, 2, 3, 4, 5]

@pytest.fixture(autouse=True)
def sample_data_auto():
    """Return some sample data."""
    print("auto use")
    return [1, 2, 3, 4, 5]

def test_sum(sample_data):
    assert sum(sample_data) == 15


def test_hello():
    print("Hello World!")


# 更多高级用法：
# scope：可以设定 fixture 的作用范围，如 function（默认）、class、module、session 等，这决定了 fixture 的生命周期和调用频率。
# autouse：如果设置为 True，那么即使测试函数没有显式引用 fixture，也会自动调用它。
# params：可以让 fixture 成为参数化测试的一部分，即为同一测试函数提供不同输入数据。
# 依赖其他 fixtures：一个 fixture 可以依赖于其他 fixtures，形成层次化的依赖关系。

@pytest.fixture(scope="module", params=[True, False])
def setup(request):
    param = request.param
    if param:
        return {"status": "active"}
    else:
        return {"status": "inactive"}

def test_status(setup):
    assert setup["status"] != "inactive"


@pytest.fixture(params=[1, 2, 3], ids=['case_1', 'case_2', 'case_3'])
def input_data(request):
    return request.param

def process_data(data):
    return data * 2

def test_process_data(input_data):
    expected_output = process_data(input_data)
    assert expected_output == input_data * 2