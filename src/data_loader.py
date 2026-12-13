
import pandas as pd

def load_dataset(file_path):
    """
    Load the FAQ dataset from a CSV file.
    """
    try:
        data = pd.read_csv(file_path)

        if "question" not in data.columns or "answer" not in data.columns:
            raise ValueError("Dataset must contain question and answer columns.")

        data = data.dropna(subset=["question", "answer"])

        print(f"Dataset loaded successfully: {len(data)} records found.")

        return data

    except FileNotFoundError:
        print("Error: Dataset file not found.")
        return None

    except Exception as error:
        print(f"Error loading dataset: {error}")
        return None
