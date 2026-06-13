import ollama

def generate_answer(question, context):

    context = context[:1000]

    prompt = f"""
Context:
{context}

Question:
{question}

Answer briefly in 3 to 5 sentences using only the context.
If the answer is not present say "I don't know".
"""

    response = ollama.chat(
        model="tinyllama",
        messages=[
            {"role": "system", "content": "You give concise answers."},
            {"role": "user", "content": prompt}
        ],
        options={"num_predict": 100}
    )

    return response["message"]["content"]