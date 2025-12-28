import os
import chromadb
import uuid
import numpy as np
from typing import Any
from ChromaManager import ChromaManager

# from EmbeddingManager import EmbeddingManager
# from DocumentChunker import DocumentChunker

class VectoreStore:

    def __init__(self,
                 collection_name: str = "pdf_documentrs",
                 persist_directory: str = "./VectorStore",
                 documents: list[Any] = [],
                 embeddings: np.ndarray = np.array([])) -> None:
        
        self.documents = documents
        self.embeddings = embeddings
        self.collection_name = collection_name
        self.persist_directory = persist_directory
        self.chroma_client = None
        self.collection = None
        self.dict_of_metadata = {}
        #self._prepare_metadata(documents=documents)
        self._initialize_vector_store()

    # def _prepare_metadata(self, documents: list[Any]) -> dict[str, Any]:
        
    #     try:
    #         if len(documents) == 0:
    #             raise ValueError("The documents should not be empty")
            
    #         for i, doc in enumerate(documents):
    #             self.dict_of_metadata[f"{i}"] = f"{doc['metadata']}" #dict(documents[i]['metadata'])  #{f"chunk_{i}", doc[0]['metadata']['source']} #doc['metadata']

    #         return self.dict_of_metadata
    #     except Exception as e:
    #         print(f"Error adding documents to the vector store collection '{self.collection_name}': {e}")
    #         raise e
        
    def _initialize_vector_store(self):
        try:
            chroma_manager = ChromaManager()
            self.collection = chroma_manager.get_collection()
            
        except Exception as e:
            print(f"Error initializing Chroma collection '{self.collection_name}': {e}")
            raise e
        
    # def add_documents(self, documents: list[Any], embeddings: np.ndarray):
    def add_documents(self):

        ids = []
        document_text = []
        embedding_list = []
        metadata_collection = []
        
        try:
            if len(self.documents) != len(self.embeddings):
                raise ValueError("The number of documents must match the number of embeddings.")

            for i, (doc, embeddings) in enumerate(zip(self.documents, self.embeddings)):

                # Generate a unique ID for each document                
                doc_id = f"docu_{uuid.uuid4().hex[:8]}_{i}"
                ids.append(doc_id)

                # document content addition
                document_text.append(doc['text'])

                metadata_object = dict(doc['metadata'])  # ensure it's a dict
                metadata_object['doc_index'] = i
                metadata_collection.append(metadata_object)

                # embedding addition
                embedding_list.append(embeddings.tolist())
                
                if self.collection is not None:
                    self.collection.add(
                        ids=ids,
                        documents=document_text,
                        embeddings=embedding_list,
                        metadatas = metadata_collection
                    )
        except Exception as e:
            print(f"Error adding documents to the vector store collection '{self.collection_name}': {e}")
            raise e
        
#**********************************************************************************************************
# This is only for the testing purpose of VectorStore class
#**********************************************************************************************************
# embeddings_manager = EmbeddingManager(model_name = "sentence-transformers/all-MiniLM-L6-v2")
# document_chunker = DocumentChunker()
# pdf_chunks = document_chunker.genreate_pdf_chunks(document_chunker.load_pdf())
# print(f"Total PDF Chunks: {len(pdf_chunks)}")
# print(pdf_chunks)
# Data_path = "data/pdf"
# generated_texts = [chunk['text'] for chunk in pdf_chunks]
# final_embeddings = embeddings_manager.generate_embeddings(generated_texts)

# vector_store = VectoreStore(documents=pdf_chunks, embeddings=final_embeddings)
# vector_store.add_documents()    