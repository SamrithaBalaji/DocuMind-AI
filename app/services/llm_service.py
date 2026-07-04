import ollama


def ask_llm(context: str, question: str):

    system_prompt = """
You are DocuMind AI, an intelligent document assistant.

Your task is to answer questions strictly using the supplied document context.

Rules:

1. Use only information available in the context.
2. Do not use general knowledge to invent an answer.
3. If the answer is not available in the context, say:
   "The information is not available in the uploaded document."
4. Give a direct and clear answer.
5. Do not explain the meaning of the user's question.
6. Do not provide generic definitions unless the document contains them.
7. If the context contains a list of skills, projects, qualifications,
   experience, or other items, clearly list them.
"""


    user_prompt = f"""
DOCUMENT CONTEXT:

{context}


USER QUESTION:

{question}


ANSWER:
"""


    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        options={
            "temperature": 0.1
        }
    )

    return response["message"]["content"]