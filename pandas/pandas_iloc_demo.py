import pandas as pd

def demo1():
    data = {'A': [1,2,3], 'B': [4,5,6]}
    df = pd.DataFrame(data)
    print(f"{df}")
    # 选择第一行
    first_row = df.iloc[0]
    print(f"first_row: {first_row}")
    # 选择前两列
    first_two_col = df.iloc[:, 0:2]
    print(f"first_two_col: {first_two_col}")
    first_two_col1 = df.iloc[:, :2]
    print(f"first_two_col1: {first_two_col1}")
    # 选择第二行的'B'列
    second_row_B_col = df.iloc[1,1]
    print(f"second_row_B_col: {second_row_B_col}")

def demo2():
    data = pd.read_csv("./file/rating_app.csv", encoding='GBK')
    print(data)
    print(type(data))
    print(data.head())
    print(data.describe())
    print(data.isnull().sum())
    print(data.iloc[0:,1])
    print(data.iloc[0,1])


if __name__ == '__main__':
    demo2()