# Quick Setup Command
# pip install langchain-core langchain-text-splitters langchain-huggingface langchain-community langchain-groq langgraph faiss-cpu sentence-transformers

import os
from typing import TypedDict

from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langgraph.graph import START, END, StateGraph

# Ensure your API key is set in the environment:
# os.environ["GROQ_API_KEY"] = "gsk_..."


# ==============================================================================
# STEP 1: CREATE RAW DATA (Simulating internal company policy / knowledge base)
# ==============================================================================
raw_texts = [
    """
    CloudCubit Engineering Leave Policy (2026):
    Full-time engineers receive 24 paid annual leaves and 10 sick leaves per calendar year.
    Unused annual leaves up to 10 days can be carried forward to the next year.
    Requests for more than 3 consecutive days require manager approval at least 2 weeks in advance.
    """,
    """
    CloudCubit Remote Work & Equipment Policy:
    Engineers work in a hybrid model with Tuesday and Thursday as mandatory in-office collaboration days.
    Every new engineer receives a laptop allowance of $1,500 and a monthly home-internet stipend of $50.
    Production deployments are strictly frozen every Friday after 4:00 PM IST unless approved by VP Engineering.
    """,
]

# Wrap raw text strings into LangChain Document objects with metadata for citations/filtering
raw_documents = [
    Document(page_content=text.strip(), metadata={"source": f"policy_doc_{idx + 1}.txt"})
    for idx, text in enumerate(raw_texts)
]


# ==============================================================================
# STEP 2: CHUNKING (Splitting documents into overlapping semantic pieces)
# ==============================================================================
# RecursiveCharacterTextSplitter tries splitting on paragraphs (\n\n), then lines (\n), then spaces
# chunk_overlap preserves context across chunk boundaries so sentences aren't cut off mid-thought
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=40,
    separators=["\n\n", "\n", ". ", " ", ""],
)
chunks = text_splitter.split_documents(raw_documents)
print(f"Total chunks created: {len(chunks)}")
# Time Complexity (Chunking): O(N) where N is total characters across all documents.


# ==============================================================================
# STEP 3: EMBEDDING & VECTOR STORE INGESTION (Converting text -> dense vectors)
# ==============================================================================
# Load open-source sentence-transformer model locally (outputs 384-dimensional vectors)
# normalize_embeddings=True ensures cosine similarity equals dot product
# Why normalize_embeddings=True? When vectors are unit-normalized (L2 norm = 1), Cosine Similarity and Dot Product yield the exact same ranking, speeding up vector search.
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    encode_kwargs={"normalize_embeddings": True},
)

# Embed all chunks and index them into an in-memory FAISS vector database
vector_store = FAISS.from_documents(documents=chunks, embedding=embedding_model)
retriever = vector_store.as_retriever(search_kwargs={"k": 2})  # Fetch top-2 most similar chunks
print("Ingestion into FAISS vector store complete.\n")
# Time Complexity (Ingestion): O(M * d) where M is number of chunks and d is embedding dimension (384).


# ==============================================================================
# STEP 4: DEFINE LANGGRAPH STATE & NODES (Retrieval -> Augmented Generation)
# ==============================================================================
# Shared state passed between nodes in the LangGraph state machine
class RAGState(TypedDict):
    question: str
    context: list[Document]
    answer: str


# Initialize LLM (temperature=0 prevents creative hallucinations during factual QA)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

prompt = ChatPromptTemplate.from_template(
    """You are a precise enterprise assistant. Answer the user's question using ONLY the provided context.
If the answer is not in the context, reply "I do not have enough information to answer that."

Context:
{context}

Question: {question}
Answer:"""
)


# Node 1: Embed the user query and retrieve top-k matching chunks from FAISS
def retrieve_node(state: RAGState) -> dict:
    retrieved_docs = retriever.invoke(state["question"])
    return {"context": retrieved_docs}


# Node 2: Format retrieved chunks into the prompt and invoke the LLM
def generate_node(state: RAGState) -> dict:
    formatted_context = "\n\n".join(
        f"[{doc.metadata['source']}]: {doc.page_content}" for doc in state["context"]
    )
    chain = prompt | llm
    response = chain.invoke({"context": formatted_context, "question": state["question"]})
    return {"answer": response.content}


# ==============================================================================
# STEP 5: BUILD & COMPILE LANGGRAPH WORKFLOW
# ==============================================================================
workflow = StateGraph(RAGState)

# Register nodes
workflow.add_node("retrieve", retrieve_node)
workflow.add_node("generate", generate_node)

# Define execution edges: START -> retrieve -> generate -> END
workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

rag_app = workflow.compile()


# ==============================================================================
# STEP 6: RUN QUERY THROUGH THE RAG GRAPH
# ==============================================================================
if __name__ == "__main__":
    user_query = "How many annual leaves can I carry forward, and when are deployments frozen?"
    result = rag_app.invoke({"question": user_query})

    print(f"Question: {result['question']}\n")
    print("Retrieved Chunks:")
    for i, doc in enumerate(result["context"], 1):
        print(f"  {i}. ({doc.metadata['source']}) -> {doc.page_content}")
    print(f"\nLLM Answer:\n{result['answer']}")