import pandas as pd

class Extractor:
    def extract_csv(self,path):
        try:
            df = pd.read_csv(path)
            return df

        except FileNotFoundError:
            print("File Not Found..!")

        except Exception as err:
            print("Error :" ,err)
