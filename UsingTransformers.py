from transformers import pipeline
from huggingface_hub import login

HF_TOKEN = "YOUR_HUGGINGFACE_TOKEN"  # Set via environment variable
model_name = "VCNRTechnologies/autotrain-zw080-fv3pu"

login(HF_TOKEN)

model = pipeline('text-generation', model=model_name, use_auth_token=HF_TOKEN)

input_text = "Once upon a time"
generated_text = model(input_text, max_length=50)

print(generated_text)