# Python的ast模块（Abstract Syntax Tree，抽象语法树）主要用于解析Python源代码并将其转换为抽象语法树的形式。这种树形结构表示了程序的语法结构，使得我们可以分析、修改甚至生成Python代码。
#
# 主要用途包括：
# 代码分析：
#
# 可以用来检查代码的语法错误，而无需运行代码。
# 分析代码结构，用于教育目的，如教授Python语法。
# 代码修改：
#
# 修改现有的Python代码，例如自动重构工具可能会利用ast模块。
# 实现代码美化器，调整代码的缩进和空格等。
# 动态代码生成：
#
# 根据某些条件自动生成Python代码，这对于元编程非常有用。
# 创建模板引擎，基于变量和条件生成不同的代码片段。
# 安全的代码执行：
#
# ast.literal_eval()函数可以安全地评估仅包含字面量和复杂表达式的字符串，常用于安全地解析配置文件而不担心恶意代码注入。



import ast
import astor
from ast_demo import validate

code = """
def hello(name):
    print(f'Hello, {name}!')
"""

# 将代码转换为AST
tree = ast.parse(code)

# 打印AST
print(ast.dump(tree))

# 从AST重新生成代码
reconstructed_code = astor.to_source(tree)
print(reconstructed_code)


# 在这个例子中，ast.parse()函数接受一个字符串参数，该字符串包含要解析的Python代码，然后返回一个Module类型的AST对象。ast.dump()函数则用于打印出AST的文本表示，而astor.to_source()函数可以从AST对象重新生成Python源代码。

code_str = "from langflow.base.data.utils import IMG_FILE_TYPES, TEXT_FILE_TYPES\nfrom langflow.base.io.chat import ChatComponent\nfrom langflow.io import DropdownInput, FileInput, MessageTextInput, MultilineInput, Output\nfrom langflow.schema.message import Message\n\n\nclass ChatInput(ChatComponent):\n    display_name = \"Chat Input\"\n    description = \"Get chat inputs from the Playground.\"\n    icon = \"ChatInput\"\n\n    inputs = [\n        MultilineInput(\n            name=\"input_value\",\n            display_name=\"Text\",\n            value=\"\",\n            info=\"Message to be passed as input.\",\n        ),\n        DropdownInput(\n            name=\"sender\",\n            display_name=\"Sender Type\",\n            options=[\"Machine\", \"User\"],\n            value=\"User\",\n            info=\"Type of sender.\",\n            advanced=True,\n        ),\n        MessageTextInput(\n            name=\"sender_name\",\n            display_name=\"Sender Name\",\n            info=\"Name of the sender.\",\n            value=\"User\",\n            advanced=True,\n        ),\n        MessageTextInput(\n            name=\"session_id\", display_name=\"Session ID\", info=\"Session ID for the message.\", advanced=True\n        ),\n        FileInput(\n            name=\"files\",\n            display_name=\"Files\",\n            file_types=TEXT_FILE_TYPES + IMG_FILE_TYPES,\n            info=\"Files to be sent with the message.\",\n            advanced=True,\n            is_list=True,\n        ),\n    ]\n    outputs = [\n        Output(display_name=\"Message\", name=\"message\", method=\"message_response\"),\n    ]\n\n    def message_response(self) -> Message:\n        message = Message(\n            text=self.input_value,\n            sender=self.sender,\n            sender_name=self.sender_name,\n            session_id=self.session_id,\n            files=self.files,\n        )\n        if self.session_id and isinstance(message, Message) and isinstance(message.text, str):\n            self.store_message(message)\n            self.message.value = message\n\n        self.status = message\n        return message\n";
parse = ast.parse(code_str)
print(ast.dump(parse))

print(astor.to_source(parse))


print(validate.extract_class_name(code_str))
print(validate.extract_function_name(code_str))