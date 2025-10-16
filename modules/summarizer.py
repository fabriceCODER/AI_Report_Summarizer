from openai import OpenAI

def summarize_text(text: str, api_key: str) -> str:
    client = OpenAI(api_key=api_key)
    prompt = f"Summarize this business report in clear, concise bullet points:\n\n{text[:10000]}"
    
    completion = client.chat.completions.create(
        model="gpt-4-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
        max_tokens=600
    )
    
    return completion.choices[0].message.content.strip()
