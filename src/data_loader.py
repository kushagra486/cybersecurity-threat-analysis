import pandas as pd

def load_data():
    return pd.read_csv('data/CloudWatch_Traffic_Web_Attack.csv')

if __name__ == '__main__':
    df = load_data()
    print(df.head())
