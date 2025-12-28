import chromadb

class ChromaManager:

    collection_name: str = "pdf_documents"
    persist_directory: str = "./VectorStore"
    collection = None
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ChromaManager, cls).__new__(cls)

            cls._instance_client = chromadb.PersistentClient(
                path=cls._instance.persist_directory)
            
            cls._instance.collection = cls._instance_client.get_or_create_collection(
                name=cls._instance.collection_name)
            
            print("ChromaManager instance created and collection loaded.")
        return cls._instance
    
    @classmethod
    def get_collection(cls) -> chromadb.Collection:
        if cls._instance and cls._instance.collection:
            return cls._instance.collection
        else:
            raise ValueError("ChromaManager instance is not initialized properly.")