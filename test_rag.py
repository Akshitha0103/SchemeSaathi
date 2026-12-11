
from src.rag.rag_pipeline import generate_answer


question = "What are the eligibility requirements for this scholarship?"

result = generate_answer(question)


print("\nSCHEMESAATHI ANSWER")
print("===================")

print(result["answer"])


print("\nSOURCE REFERENCES")
print("=================")

for source in result["sources"]:

    print(
        f"Document: {source['source']}, "
        f"Page: {source['page']}"
    )
