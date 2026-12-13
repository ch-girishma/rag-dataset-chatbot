
    def search(self, question, top_k=3):

        # Check whether the database contains documents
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
