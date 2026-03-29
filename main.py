from src.extractor import Extractor
from src.transformer import Transformer
from src.loader import Loader
from src.report import Reporter

def main():

    print("....Pipeline Started....")
    extract = Extractor()
    df = extract.extract_csv("data/sales_data.csv")
    
    transform = Transformer()
    df = transform.clean_data(df)

    loader = Loader()
    loader.load_to_mysql(df)

    report = Reporter()
    report.generate_all_reports(df)
    
    print("....Pipeline Completed Successfully....")


if __name__ == "__main__":
    main()
