# AI Research Assistant

This repository contains a Multi-Agent AI system acting as an AI Research Assistant. It is capable of answering user queries using Retrieval-Augmented Generation (RAG), external tools, and dynamic agent orchestration. The system uses the **Agno Agent OS** framework, **OpenRouter** (for LLM inference), and **DuckDB** for vector storage.

## Architecture

The system implements a Coordinator-Worker pattern:

```mermaid
graph TD
    User([User]) --> UI[Rich CLI / UI]
    UI --> Coordinator[Coordinator Agent]
    
    Coordinator -- Classify Query --> Routing{Query Category}
    
    Routing -- "MATH, WEB_SEARCH, GENERAL" --> GeneralAgent[General Agent]
    Routing -- "RAG" --> RetrieverAgent[Retriever Agent]
    
    GeneralAgent -- "Math Queries" --> CalculatorTool[(Calculator Tool)]
    GeneralAgent -- "Search Queries" --> WebSearchTool[(Web Search Tool)]
    
    RetrieverAgent --> RAGTool[(RAG Search Tool)]
    RAGTool --> DuckDB[(DuckDB Vector Store)]
    
    DocumentLoader[Document Loader] --> Chunker[Chunker]
    Chunker --> Embedder[Embedder - sentence-transformers]
    Embedder --> DuckDB
    
    GeneralAgent --> UI
    RetrieverAgent --> UI
```

## Features

1. **Multi-Agent Setup**:
   - **Coordinator Agent**: Intercepts queries, uses an LLM to classify intent (RAG, MATH, WEB_SEARCH, GENERAL), and routes the task to the specialized agent.
   - **Retriever Agent**: Dedicated to querying the DuckDB knowledge base and synthesizing answers from retrieved chunks.
   - **General Agent**: Equipped with tools (Calculator, Web Search) to handle logical, mathematical, and internet-based queries.

2. **RAG Pipeline (DuckDB)**:
   - Uses `pypdf` for PDF loading and standard Python IO for Markdown/Text.
   - Text is chunked with a sliding window approach (`chunker.py`).
   - Uses `sentence-transformers` (`all-MiniLM-L6-v2`) to generate local embeddings.
   - Stores and retrieves vectors using DuckDB's `array_cosine_similarity` functionality.

3. **Tools**:
   - **Calculator**: Evaluates complex mathematical strings.
   - **Web Search (Mocked)**: Returns deterministic context based on keywords to demonstrate tool calling.

4. **Transparent CLI**:
   - Built with the `rich` library.
   - Displays the Query Classification logic, the Handling Agent, any Retrieved RAG Context, and the Final Answer.

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your OpenRouter API Key:
   ```bash
   # Create a .env file based on .env.example
   echo "OPENROUTER_API_KEY=your_key_here" > .env
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## Design Decisions & Trade-offs

- **DuckDB for RAG vs. Dedicated Vector DB**: 
  - *Decision*: We used DuckDB with `array_cosine_similarity` instead of an established vector DB (e.g., Pinecone, Qdrant) or Agno's native PgVector integration.
  - *Trade-off*: DuckDB is incredibly lightweight, local-first, and requires no separate server setup, making it perfect for an embedded RAG system. However, it might not scale to billions of vectors as efficiently as a dedicated Approximate Nearest Neighbor (ANN) index like HNSW in LanceDB or Qdrant without specialized extensions.
- **Routing vs. Monolithic Agent**:
  - *Decision*: We explicitly classify queries first and route them.
  - *Trade-off*: This reduces unnecessary RAG tool calls (saving time and tokens) and prevents a single agent from getting confused by too many tools. The downside is a slight latency increase on the initial turn due to the classification step.
- **Local Embeddings vs. API Embeddings**:
  - *Decision*: `sentence-transformers` runs locally.
  - *Trade-off*: It's completely free and private, but requires the user to download the model weights (~80MB) on the first run, which takes time.
