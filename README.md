RAG Pipeline: Advanced Retrieval & Generation
This project demonstrates how to build a robust Retrieval-Augmented Generation (RAG) pipeline from scratch using LangChain. It builds upon a previously established data ingestion pipeline to create an intelligent query system.

Project Overview
This implementation focuses on the second phase of the RAG lifecycle: the Query Retrieval Pipeline. The goal is to leverage LLMs to generate summarized, context-aware responses based on user queries against a vector database.

Key Features
Integration with GROQ: Uses ChatGroq as the LLM engine for efficient response generation.
Simple RAG Pipeline (0:43 - 9:50): A foundational implementation that retrieves relevant context from a vector store and passes it to the LLM with custom prompt engineering.
Enhanced RAG Pipeline (10:12 - 14:10): An advanced version that includes:
Source metadata and page number tracking.
Similarity score calculation.
Context previewing.
Advanced Features (14:15 - 15:45): Includes implementations for streaming, citation handling, and history-aware summarization.
Getting Started
Environment Setup: Ensure you have your GROQ_API_KEY set up in your .env file.
Dependencies: Install the required libraries, including langchain-groq and python-dotenv.
Retrieval: The system utilizes a pre-built retriever class to fetch context based on vector similarity.
How It Works
Query Processing: Converts user input into vectors using the same embedding model as the ingestion phase.
Retrieval: Queries the vector database to fetch the most relevant context chunks (top-k configuration).
Augmentation: Combines the retrieved context with a system prompt.
Generation: Invokes the LLM (e.g., Gemma-2) to synthesize a precise answer.
