from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from Daraz.data_converter import DataConverter
from Daraz.config import Config

class DataIngestor:
    def __init__(self):
        self.embedding = HuggingFaceEndpointEmbeddings(model=Config.EMBIDDING_MODEL)
        self.vstore = AstraDBVectorStore(
            embedding=self.embedding,
            collection_name="daraz_database",
            api_endpoint=Config.ASTRA_DB_API_ENDPOINT,
            token=Config.ASTRA_DB_APPLICATION_TOKEN,
            namespace=Config.ASTRA_DB_KEYSPACE
        )

    def ingest_data(self, load_existing=True):
        if load_existing==True:
            return self.vstore
        
        docs = DataConverter(file_path="Data/Daraz_smartphones.csv").convert()

        self.vstore.add_documents(docs)
        return self.vstore

if __name__ == "__main__":
    ingestor = DataIngestor()
    ingestor.ingest_data(load_existing=False)
    print("Data ingestion completed.")