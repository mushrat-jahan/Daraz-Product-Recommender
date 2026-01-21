import pandas as pd
from langchain_core.documents import Document
# from langchain_core.document_loaders import DataFrameLoader

class DataConverter:
    def __init__(self, file_path: str):
        self.file_path = file_path

        def convert(self):
            # Load the CSV file into a DataFrame
            df = pd.read_csv(self.file_path)[["product title", "rating"]]

            docs = [
                Document(page_content=row['rating'], metadata={"product_name" : row["product title"]}) 
                for _, row in df.iterrows()
            ]
            return docs
        

