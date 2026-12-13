
from src.vector_store import VectorStore


class ChatBot:

    def __init__(self):
        self.vector_store = VectorStore()

    def get_response(self, question):

        # Search for relevant information
        results = self.vector_store.search(question, top_k=3)

        documents = results["documents"][0]
        distances = results["distances"][0]

        # Check whether relevant information exists
        if not documents or distances[0] > 0.8:
            return "Sorry, I could not find this information in the dataset."

        # Extract the answer from the retrieved document
        best_document = documents[0]

        answer = best_document.split("Answer:", 1)[1].strip()

        return answer
