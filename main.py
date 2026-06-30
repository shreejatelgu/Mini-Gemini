from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware
# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins =["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers=["*"]
)
# Initialize the Generative AI model
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")


class Prompt_Response(BaseModel): #this class defines the structure of the request body for the /generate endpoint  
    prompt: str

@app.post("/generate")
def generate_response(request: Prompt_Response):
    print("Received request:", request.prompt)
    # Here you can add your logic to generate a response based on the request
    response = model.generate_content(request.prompt)  # Use the Generative AI model to generate content based on the prompt
    return {
        "response": response.text
        }