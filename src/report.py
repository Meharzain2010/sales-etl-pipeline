import matplotlib.pyplot as plt
import seaborn as sns
import os

class Reporter:
    def __init__(self):
        os.makedirs("reports", exist_ok=True)
        sns.set(style="whitegrid")

    def sales_by_category(self, df):
        try:
            plt.figure(figsize=(10,6))
            sns.barplot(
            x="category",
            y="sales",
            data=df,
            estimator=sum,
            errorbar=None,
            hue="category",
            palette="viridis",
            legend=False
            )
            plt.title("Total Sales by Category")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig("reports/category_sales.png")
            plt.close()
            print("Report generated: reports/category_sales.png")
        except Exception as err:
            print(f"Error generating category sales report: {err}")

    def sales_trend(self, df):
        try:
            plt.figure(figsize=(12,6))
            df_sorted = df.sort_values("ship_date")
            sns.lineplot(data=df_sorted, x="ship_date", y="sales")
            plt.title("Sales Trend Over Time")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig("reports/sales_trend.png")
            plt.close()
            print("Report generated: reports/sales_trend.png")
        except Exception as err:
            print(f"Error generating sales trend report: {err}")

    def profit_by_category(self, df):
        try:
            plt.figure(figsize=(10,6))
            sns.barplot(x="category", y="profit", data=df, estimator=sum, errorbar=None,hue = "category", palette="coolwarm")
            plt.title("Total Profit by Category")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig("reports/category_profit.png")
            plt.close()
            print("Report generated: reports/category_profit.png")
        except Exception as err:
            print(f"Error generating category profit report: {err}")

    def sales_distribution(self, df):
        try:
            plt.figure(figsize=(10,6))
            sns.histplot(df["sales"], bins=30, kde=True, color="skyblue")
            plt.title("Sales Distribution")
            plt.tight_layout()
            plt.savefig("reports/sales_distribution.png")
            plt.close()
            print("Report generated: reports/sales_distribution.png")
        except Exception as err:
            print(f"Error generating sales distribution report: {err}")

    def profit_distribution(self, df):
        try:
            plt.figure(figsize=(10,6))
            sns.histplot(df["profit"], bins=30, kde=True, color="lightgreen")
            plt.title("Profit Distribution")
            plt.tight_layout()
            plt.savefig("reports/profit_distribution.png")
            plt.close()
            print("Report generated: reports/profit_distribution.png")
        except Exception as err:
            print(f"Error generating profit distribution report: {err}")

    def sales_by_subcategory(self, df):
        try:
            plt.figure(figsize=(12,6))
            sns.barplot(x="sub_category", y="sales", data=df, estimator=sum, errorbar=None, hue = "category",palette="magma")
            plt.title("Total Sales by Sub-Category")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig("reports/subcategory_sales.png")
            plt.close()
            print("Report generated: reports/subcategory_sales.png")
        except Exception as err:
            print(f"Error generating sub-category sales report: {err}")

    def generate_all_reports(self, df):
        """Generate all reports in one go"""
        self.sales_by_category(df)
        self.sales_trend(df)
        self.profit_by_category(df)
        self.sales_distribution(df)
        self.profit_distribution(df)
        self.sales_by_subcategory(df)
        print("🎯 All reports generated in reports/ folder!")