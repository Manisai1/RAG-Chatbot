from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA

def main():
    # Load vector DB
    vectordb = Chroma(
        persist_directory="data/vector_store",
        embedding_function=OpenAIEmbeddings()
    )

    # Create retriever
    retriever = vectordb.as_retriever()

    # LLM
    llm = ChatOpenAI()

    # QA chain
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)

    # Input
    query = input("Ask your question: ")

    # Get answer
    response = qa.run(query)

    print("\nAnswer:", response)

if __name__ == "__main__":
    main()