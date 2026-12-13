
import chromadb
from sentence_transformers import SentenceTransformer


class VectorStore:

    def __init__(self):

        # Load embedding model
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        # Create persistent ChromaDB database
        self.client = chromadb.PersistentClient(
            path="chroma_db"
        )

        # Create collection
        self.collection = self.client.get_or_create_collection(
            name="university_faq"
        )

    def add_documents(self, data):

        for index, row in data.iterrows():

            text = (
                f"Question: {row['question']} "
                f"Answer: {row['answer']}"
            )

            embedding = self.model.encode(text).tolist()

            self.collection.upsert(
                ids=[str(index)],
                documents=[text],
                embeddings=[embedding]
            )

        print("Documents successfully stored in vector database.")

    def search(self, question, top_k=3):

        total_documents = self.collection.count()

        if total_documents == 0:
            return {
                "documents": [[]],
                "distances": [[]]
            }

        query_embedding = self.model.encode(
            question
        ).tolist()

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, total_documents)
        )

        return results
