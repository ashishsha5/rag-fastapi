from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

DB_DIR = "vector_db"


class RAGEngine:

    def __init__(self):

        # Embeddings
        self.embeddings = OpenAIEmbeddings()

        # Load Vector DB
        self.db = FAISS.load_local(DB_DIR, self.embeddings)

        self.retriever = self.db.as_retriever(search_kwargs={"k": 4})

        # LLM
        self.llm = ChatOpenAI(
            model="gpt-4",
            temperature=0
        )

        # Prompt
        self.prompt = ChatPromptTemplate.from_template(
            """
            Answer ONLY using the context below.
            If answer not found, say "Not in documents".

            Context:
            {context}

            Question:
            {question}
            """
        )

        # RAG Chain (Modern LCEL style)
        self.chain = (
            {
                "context": self.retriever,
                "question": RunnablePassthrough()
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

    def ask(self, question: str):

        answer = self.chain.invoke(question)

        return {
            "answer": answer
        }