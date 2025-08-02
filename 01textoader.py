from langchain_community.document_loaders import PyPDFLoader ,TextLoader, DirectoryLoader

loader = TextLoader("tesla.txt")
docs = loader.load()

#print(docs)
#print(len(docs))
print(docs[0].metadata)








