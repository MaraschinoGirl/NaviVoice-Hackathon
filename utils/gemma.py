import ollama

def ask_gemma(prompt):
    response = ollama.chat(
        model='gemma:2b',
        messages=[{"role": "user", "content": prompt}]
    )
    return response['message']['content']
