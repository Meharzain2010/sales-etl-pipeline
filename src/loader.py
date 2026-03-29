import mysql.connector

class Loader:
    def load_to_mysql(self , df):
        conn = None
        try:
            conn = mysql.connector.connect(
                host = "localhost",
                user = "root",
                password = "pass123",
                database = "sales_pipeline"
            )


            cursor = conn.cursor()
            query = """
                    INSERT into sale
                    VALUES
                    (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                    
                    """
            data = [tuple(row) for row in df.itertuples(index = False)]
            cursor.executemany(query,data)
            conn.commit()
            print(f"{cursor.rowcount} rows inserted successfully...!")

        except mysql.connector.Error as err:
            print("MySQL Error : ",err)
            print(f"Could not load to MySQL. Saving {len(df)} rows to CSV instead...")
            df.to_csv("data/processed_sales_data.csv", index=False)
            print("Data saved to: data/processed_sales_data.csv")

        finally:
            if conn is not None and conn.is_connected():
                cursor.close()
                conn.close()

        