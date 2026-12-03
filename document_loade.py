from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter



file_paths = [
   "kaveri-hospital-handbook.pdf"
]


loader = UnstructuredLoader(file_paths)


doc = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=25, chunk_overlap=10)
texts = text_splitter.split_documents(doc)

print(texts[:1])