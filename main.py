from ollama import chat
from pydantic import BaseModel
import gradio as gr

class Country(BaseModel):
    name : str
    capital : str
    languages : list[str]

def ask(questions : str) -> object:
    

    response = chat(
        model='llama3.2:1b',
        messages=[{'role' : 'user', 'content' : questions}],        
    )
    return response.message.content

def main():

    demo = gr.Interface(
        fn=ask,
        inputs=["textbox"],
        outputs=["textbox"]
    )

    demo.launch(share=True)
    
    


if __name__ == "__main__":
    main()
