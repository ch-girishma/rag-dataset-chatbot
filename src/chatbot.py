
from pathlib import Path

from src.vector_store import VectorStore
from src.data_loader import load_dataset


class ChatBot:

    def __init__(self):
        self.vector_store = VectorStore()

        if self.vector_store.collection.count() == 0:

            # Get the dataset path reliably
            project_folder = Path(__file__).resolve().parent.parent
            dataset_path = project_folder / "data" / "dataset.csv"

            data = load_dataset(str(dataset_path))

            if data is None or data.empty:
                raise ValueError(
                    f"Dataset could not be loaded: {dataset_path}"
                )

            self.vector_store.add_documents(data)

        print(
            "Documents in vector database:",
            self.vector_store.collection.count()
        )

    def get_response(self, question):

        results = self.vector_store.search(question, top_k=3)

        documents = results["documents"][0]
        distances = results["distances"][0]

        if not documents or distances[0] > 0.8:
            return "Sorry, I could not find this information in the dataset."

        best_document = documents[0]
        answer = best_document.split("Answer:", 1)[1].strip()

        return answer
