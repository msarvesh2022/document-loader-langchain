from langchain_community.document_loaders import PyPDFLoader , DirectoryLoader
# loader = PyPDFLoader("D:\Langchain Campus X\Document Loader Langchain\Books\data analyst interview ques interviewbit.pdf")
loader = DirectoryLoader(path="Books", glob="*.pdf",loader_cls=PyPDFLoader)
docs= loader.load()
# print(len(docs))

print(docs[28].metadata)





