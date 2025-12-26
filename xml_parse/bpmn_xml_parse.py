import json
from lxml import etree


def parse_bpmn(xml_file):
    # 加载XML文件
    tree = etree.parse(xml_file)

    # 初始化JSON字典
    bpmn_json = {"processes": []}

    # 获取根节点
    root = tree.getroot()

    # 查找所有的流程定义
    process_definitions = root.findall('.//{http://www.omg.org/spec/BPMN/20100524/MODEL}process')

    for process_def in process_definitions:
        process_id = process_def.attrib['id']
        process_name = process_def.attrib.get('name', '')

        # 每个流程的节点列表
        nodes = []

        # 查找流程中的所有节点
        for child in process_def.iterchildren():
            if '{http://www.omg.org/spec/BPMN/20100524/MODEL}' in child.tag:
                tag = child.tag.split('}')[-1]
                attributes = {k: v for k, v in child.attrib.items()}

                # 添加节点到列表
                nodes.append({"type": tag, "attributes": attributes})

        # 将流程及其节点添加到JSON字典
        bpmn_json["processes"].append({
            "id": process_id,
            "name": process_name,
            "nodes": nodes
        })

    return bpmn_json


def save_as_json(data, output_file):
    with open(output_file, 'w') as f:
        json.dump(data, f, indent=4)


# 主程序入口
if __name__ == '__main__':
    input_file = 'bpmn.xml'  # 输入的BPMN XML文件
    output_file = 'output.json'  # 输出的JSON文件

    parsed_data = parse_bpmn(input_file)
    save_as_json(parsed_data, output_file)
