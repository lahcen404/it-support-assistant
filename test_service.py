from app.rag.service import ask_question

result = ask_question("My computer won't turn on. What should I check?")

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")
for source in result["sources"]:
    print(source)