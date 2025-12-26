def trans_ip():
    lines = []
    with open("./data/machine_ip.txt") as file:
        for line in file:
            line = line.strip()
            lines.append(line)
    print(f"machine size: {len(lines)}")
    # 33.52.126.237
    for line in lines:
        print(f'{line} : {format_ip(line)}')


def format_ip(ip):
    parts = ip.split('.')
    # 对每部分进行检查，如果长度小于 3 则在其前填充零
    formatted_parts = [f'{int(part):03d}' for part in parts]
    # 将处理后的各部分重新组合成字符串
    return ''.join(formatted_parts)


if __name__ == "__main__":
    trans_ip()