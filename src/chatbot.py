from src.vector_store import VectorStore
from src.data_loader import load_dataset


class ChatBot:

    def __init__(self):
        self.vector_store = VectorStore()

        # Load dataset if the vector database is empty
        if self.vector_store.collection.count() == 0:

            data = load_dataset("data/dataset.csv")

            if data is not None:
                self.vector_store.add_documents(data)

    def get_response(self, question):

        results = self.vector_store.search(question, top_k=3)

        documents = results["documents"][0]
        distances = results["distances"][0]

        if not documents or distances[0] > 0.8:
            return "Sorry, I could not find this information in the dataset."

        best_document = documents[0]

        answer = best_document.split("Answer:", 1)[1].strip()

        return answer
