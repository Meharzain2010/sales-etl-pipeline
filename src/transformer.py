import pandas as pd

class Transformer:
    def clean_data(self, df):
        df = df.drop_duplicates()
        df = df.dropna()
        df["order_date"] = pd.to_datetime(df["order_date"] , format = '%d/%m/%Y')
        df["ship_date"] = pd.to_datetime(df["ship_date"], format = '%d/%m/%Y')
        df["profit"] = df["profit"].astype(int)
        df["shipping_cost"] = df["shipping_cost"].astype(int)
        return df


