from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

data = PyPDFLoader("Document_Loader/End-to-End_Multiview_Fuzzy_Clustering.pdf")

template = ChatPromptTemplate(
            [
                ("system", "You are a helpful AI that summarizes the text"),
                ("human", "{data}")
            ]
        )

docs = data.load()

model = ChatMistralAI(model = "mistral-small-2506")

prompt = template.format_messages(data = docs)

result = model.invoke(prompt)

print(result.content)