
# Test Report – RAG-Based Dataset Chatbot

## 1. Testing Overview

The chatbot was tested to verify dataset loading, embedding generation, vector storage, semantic search, answer retrieval, fallback handling, and the Streamlit interface.

## 2. Test Cases

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Load FAQ dataset | Load 6 records | 6 records loaded | PASS |
| TC02 | Generate embeddings | Generate text embeddings | Model loaded successfully | PASS |
| TC03 | Store documents | Store 6 records in ChromaDB | 6 documents stored | PASS |
| TC04 | Semantic search | Retrieve relevant documents | Relevant documents retrieved | PASS |
| TC05 | Admission question | Return admission information | Correct answer returned | PASS |
| TC06 | Courses question | Return available courses | Correct answer returned | PASS |
| TC07 | Hostel question | Return hostel information | Correct answer returned | PASS |
| TC08 | Unrelated question | Return fallback response | Correct fallback returned | PASS |
| TC09 | Chat interface | Display user and assistant messages | Working | PASS |
| TC10 | Clear conversation | Clear chat history | Working | PASS |

## 3. Testing Result

- Total test cases: 10
- Passed: 10
- Failed: 0

## 4. Conclusion

The RAG-Based Dataset Chatbot successfully loads FAQ data, generates embeddings, stores documents in ChromaDB, retrieves relevant information using semantic search, and displays answers through a Streamlit interface.

The chatbot also handles unrelated questions using a fallback response.

All listed functional tests passed successfully.
