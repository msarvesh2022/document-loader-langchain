from langchain_community.document_loaders import WebBaseLoader
url = "https://www.geeksforgeeks.org/artificial-intelligence/rag-with-langchain/"
loader = WebBaseLoader(url)
docs = loader.load()
print(len(docs))
#print(docs[0].metadata)
print(docs[0].metadata)
print(docs)







