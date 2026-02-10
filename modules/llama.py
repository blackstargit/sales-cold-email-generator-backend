import os

from .read_json_file import read_json_file
from ctransformers import AutoModelForCausalLM

def get_llm():
    # Set gpu_layers to the number of layers to offload to GPU. Set to 0 if no GPU acceleration is available on your system.
    llm = AutoModelForCausalLM.from_pretrained(
        "TheBloke/Llama-2-7b-Chat-GGUF",
        model_file="llama-2-7b-chat.q4_K_M.gguf",
        model_type="llama",
        gpu_layers=0,
    )

    return llm


def get_answer():
    current_dir = os.path.dirname(__file__)
    file_path = "..\\assets\\user_profiles.json"
    path = os.path.join(current_dir, file_path)
    
    user_profiles = read_json_file(path)

    # we can run this file at the start of run server which will save a little time
    llm = get_llm()
    result = ""

    for i, user_profile in enumerate(user_profiles):
        profile_str = (
            "Based on the following user information, provide 2 icebreakers: User Profile: ["
            + str(user_profile)
            + "] Please format your response as bullet points and include no additional information."
        )

        print(f"Starting LLaMa for user profile {i + 1}...")

        res = llm(profile_str)
        # res = llm("tallest mountain in the world?")
        delimiter = "\n\n------------------------------------------------------------\n\n"

        result += res + delimiter

    print("Final result:", result)
    return result