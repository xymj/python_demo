def read_ids_in_batches(filename, batch_size=1000):
    with open(filename, 'r', encoding='utf-8') as f:
        batch = []
        for line in f:
            # 去除换行符和空格
            uuid = line.strip()
            if uuid:  # 忽略空行
                batch.append(uuid)
                if len(batch) == batch_size:
                    yield batch
                    batch = []
        # 处理最后一批不足 batch_size 的数据
        if batch:
            yield batch

def generate_sql(batch):
    quoted_ids = ','.join(f"'{uid}'" for uid in batch)
    return f"select id from test where id in ({quoted_ids});"

# 主程序
if __name__ == "__main__":
    filename = "./data/repaired_ids.txt"  # 替换为你的文件路径
    seen = set()
    for i, batch in enumerate(read_ids_in_batches(filename, batch_size=1000), start=1):
        # sql = generate_sql(batch)
        for uuid in batch:
            if uuid in seen:
                print(f"-- Duplicate Batch {uuid} detected!")
            else:
                seen.add(uuid)
        print(f"-- Batch {i}")
        print(seen)
        print(len(seen))
        print()  # 空行分隔


