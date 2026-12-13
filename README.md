
# RAG-Based Dataset Chatbot

## Project Overview

This project is a Retrieval-Augmented Generation (RAG)-based chatbot that answers user questions using information stored in a university FAQ dataset.

It uses Sentence Transformers to generate text embeddings and ChromaDB to store and retrieve relevant information through semantic search.

The application provides an interactive chat interface using Streamlit.

## Features

- Loads question-answer data from a CSV dataset.
- Generates embeddings using Sentence Transformers.
- Stores document embeddings in ChromaDB.
- Performs semantic search to retrieve relevant information.
- Returns answers based on the retrieved dataset.
- Provides a fallback response for unrelated questions.
- Maintains chat history.
- Supports clearing the conversation.

## Technologies Used

- Python
- Pandas
- Sentence Transformers
- ChromaDB
- Streamlit

## Project Structure

rag-dataset-chatbot/
│
├── data/
│   └── dataset.csv
│
├── src/
│   ├── data_loader.py
│   ├── vector_store.py
│   └── chatbot.py
│
├── app.py
├── requirements.txt
├── README.md
└── test_report.md

## Installation

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## Example Questions

- What is the admission process?
- What courses are available?
- Is hostel accommodation available?
- How can I pay my fees?

## Expected Behaviour

The chatbot retrieves relevant answers from the FAQ dataset.

If the requested information is not available, it returns:

"Sorry, I could not find this information in the dataset."

## Future Improvements

- Support additional datasets.
- Improve retrieval accuracy.
- Integrate a Large Language Model for grounded answer generation.
- Add document upload functionality.
