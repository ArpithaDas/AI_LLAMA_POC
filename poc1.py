from huggingface_hub import InferenceClient
import json

from huggingface_hub import InferenceClient

client = InferenceClient(api_key="YOUR_HUGGINGFACE_TOKEN")  # Set via environment variable

messages = [
	{
		"role": "user",
		"content": "Which is the capital of India"
	}
]

completion = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3-8B-Instruct", 
	messages=messages, 
	max_tokens=500
)

print(completion.choices[0].message)