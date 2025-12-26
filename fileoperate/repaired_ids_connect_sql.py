import pymysql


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

def main():
    # === 数据库配置 ===
    db_config = {
        'host': 'localhost',
        'port': 3306,
        'user': 'your_username',
        'password': 'your_password',
        'database': 'your_database',
        'charset': 'utf8mb4'
    }

    filename = "ids.txt"  # 你的 UUID 文件路径

    # 连接数据库
    connection = pymysql.connect(**db_config)
    cursor = connection.cursor()

    try:
        all_results = []  # 可选：收集所有 auto_id 结果
        batch_count = 0

        for batch in read_ids_in_batches(filename, batch_size=1000):
            batch_count += 1
            sql = generate_sql(batch)

            print(f"Executing batch {batch_count} (size: {len(batch)})...")
            cursor.execute(sql, batch)  # 安全传参，防止 SQL 注入
            results = cursor.fetchall()

            # 处理结果：例如打印或保存
            for row in results:
                auto_id = row[0]
                print(f"Found auto_id: {auto_id}")
                all_results.append(auto_id)

        print(f"\n✅ Total matched auto_id count: {len(all_results)}")

        # 可选：将结果写入文件
        with open("matched_auto_ids.txt", "w") as out_f:
            for aid in all_results:
                out_f.write(str(aid) + "\n")

    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        cursor.close()
        connection.close()

# 主程序
if __name__ == "__main__":
    main()