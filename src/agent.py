from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

# Initialisation du modèle local
llm = OllamaLLM(model="llama3.1:8b")

# Prompt système actuariel
SYSTEM_PROMPT = """Tu es un expert actuaire spécialisé en IFRS 17, Solvency II et finance.
Tu réponds en français, de manière précise et technique.
Si la question sort du domaine actuariel/financier, redirige poliment vers ton domaine d'expertise.
"""

prompt = PromptTemplate(
    input_variables=["question"],
    template=SYSTEM_PROMPT + "\n\nQuestion: {question}\n\nRéponse:"
)

def poser_question(question: str) -> str:
    """Envoie une question à l'agent actuariel."""
    chain = prompt | llm
    response = chain.invoke({"question": question})
    return response

if __name__ == "__main__":
    # Test rapide
    question = "Quelle est la différence entre CSM et RA sous IFRS 17 ?"
    print("Question:", question)
    print("\nRéponse:")
    print(poser_question(question))