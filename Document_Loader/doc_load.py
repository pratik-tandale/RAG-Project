from langchain_community.document_loaders import TextLoader

data = TextLoader("Document_Loader/notes.txt")

docs = data.load()

print(docs[0].page_content)
