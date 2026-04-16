from huggingface_hub import InferenceClient
import json

# Initialize the Hugging Face client with your API key
client = InferenceClient(api_key="YOUR_HUGGINGFACE_TOKEN") # Set via environment variable

# Define the instruction for generating test cases
my_prompt = """
You are an expert in automotive functional requirements, specializing in generating test cases for vehicle lighting systems.  

Use the glossary and context provided below:
### Glossary:
- *SLML*: Smart Lighting Module Left  
- *SLMR*: Smart Lighting Module Right  
- *BCM*: Body Control Module  
- *LowBeam Activation*: The process of activating low-beam lights based on commands from the BCM.  

### Context:
- The system operates based on the `BCM_FD_2.LowBeamCmd` signal from the Body Control Module.  
- Signal values are:  
  - 0x0 = Off  
  - 0x1 = Right  
  - 0x2 = Left  
  - 0x3 = Both  
- Lighting module behavior depends on two additional factors:  
  - *EE_MountingSide_Detection*: Indicates module mounting side (Left or Right).  
  - *Hybrid_Type*: Specifies vehicle type (e.g., not a Battery Electric Vehicle).  
  - Possible scenarios for `BCM_FD_2.LowBeamCmd`:  
   - Left or Both (`0x2` or `0x3`)  
   - Right or Both (`0x1` or `0x3`)  
   - Off (`0x0`)  

### Task:
Generate detailed test cases covering all permutations and combinations of the input scenarios in **JSON format**, adhering to the example structure provided below.

Use the example below for formatting:

Example:
sameple_input = If `EE_MountingSide_Detection` == Left, `Hybrid_Type` != Battery Electric Vehicle, and `BCM_FD_2.LowBeamCmd` == Left or Both (`0x2` or `0x3`), then SLML shall:  
- Set the internal signal `L_LowBeamLight.Cmd` = SET.  
- Turn ON the `L_LowBeam.Light` output with the following parameters.  
Otherwise, it does not activate the low-beam light.

### Now Generate Test Cases:
- Include all the variations with (Left or Both, Right or Both and Off)  
- Provide inputs (`EE_MountingSide_Detection`, `Hybrid_Type`, `BCM_FD_2.LowBeamCmd`) and expected outputs for each scenario.  
- Ensure thorough coverage of all conditions.
- Give all the cases

"""

# my_prompt = '''
# You are an expert in automotive functional requirements, specializing in generating test cases for vehicle lighting systems.  
# Use the glossary and context provided below:

# ### Glossary:
# - *SLML*: Smart Lighting Module Left  
# - *SLMR*: Smart Lighting Module Right  
# - *BCM*: Body Control Module  
# - *LowBeam Activation*: The process of activating low-beam lights based on commands from the BCM.  

# ### Context:
# - The system operates based on the `BCM_FD_2.LowBeamCmd` signal from the Body Control Module.  
# - Signal values are:  
#   - 0x0 = Off  
#   - 0x1 = Right  
#   - 0x2 = Left  
#   - 0x3 = Both  

# - Lighting module behavior depends on:  
#   - *EE_MountingSide_Detection*: Indicates module mounting side (Left or Right).  
#   - *Hybrid_Type*: Specifies vehicle type (e.g., not a Battery Electric Vehicle).  

# - Possible scenarios for `BCM_FD_2.LowBeamCmd`:  
#   - Left or Both (`0x2` or `0x3`)  
#   - Right or Both (`0x1` or `0x3`)  
#   - Off (`0x0`)  

# ### Task:
# Generate detailed test cases covering all permutations and combinations of the input scenarios in **JSON format**, adhering to the example structure provided below. Ensure that all the cases align with the described combinations:  
# 1. Left or Both  
# 2. Right or Both  
# 3. Off  

# Use the example below for formatting:

# Example:
# sameple_input = If `EE_MountingSide_Detection` == Left, `Hybrid_Type` != Battery Electric Vehicle, and `BCM_FD_2.LowBeamCmd` == Left or Both (`0x2` or `0x3`), then SLML shall:  
# - Set the internal signal `L_LowBeamLight.Cmd` = SET.  
# - Turn ON the `L_LowBeam.Light` output with the following parameters.  
# Otherwise, it does not activate the low-beam light.

# ### Now Generate Test Cases:
# - Include at least 5 variations for each scenario (`Left or Both`, `Right or Both`, `Off`).  
# - Provide inputs (`EE_MountingSide_Detection`, `Hybrid_Type`, `BCM_FD_2.LowBeamCmd`) and expected outputs for each scenario.  
# - Ensure thorough coverage of all conditions and dependencies.

# '''

# Define messages for LLaMA with the instruction
messages = [
    {
        "role": "user",
        "content": my_prompt
    }
]

# Call the LLaMA model for generating test cases
completion = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    #model = "meta-llama/Meta-Llama-3-70B-Instruct",
    messages=messages,
    max_tokens=2000,
    seed= 3690
)




# Print the generated test cases
print(completion.choices[0].message["content"])

# # Optional: Save the output to a JSON file
output = {
    "generated_test_cases": completion.choices[0].message["content"]
}
with open("generated_test_cases.json", "w") as f:
    json.dump(output, f, indent=4)

print("Test cases saved to 'generated_test_cases.json'")