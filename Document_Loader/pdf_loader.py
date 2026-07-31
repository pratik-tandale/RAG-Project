from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("Document_Loader/End-to-End_Multiview_Fuzzy_Clustering.pdf")

docs = data.load()

print(len(docs))