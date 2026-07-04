import gradio as gr
import subprocess

global Contestent
Contestent = {}

class Game:
    def __init__(self , name ):
        self.question_no=0
        self.name=name
        self.score=0
        print("player added")

        self.new_question()
        
        
    def new_question(self):
        print("Next Question")

def submit_fn(name , editor1 ,editor2):
    global Contestent
    
    if name not in Contestent:
        print("New player")
        g1 = Game(name)
        Contestent.update({name : g1})
        return
    print("old player")
    temp = Contestent[name]
    temp.question()
            
         
with gr.Blocks() as demo:
    with gr.Row():
        with gr.Column():
            name = gr.Textbox(max_lines=1 , label="Name")
            print("Hello world")
        with gr.Column():
            gr.Label(value = "FLip It" , show_label=False)
            
        with gr.Column():
            pass
        
        
    with gr.Row():
        with gr.Column():
            
            editor1 = gr.Code( render = False)
            output1 = gr.TextArea(render = False , max_lines=7)
            
        with gr.Column():
            editor2 = gr.Code(render=False)
            output2 = gr.TextArea(render=False)
            
    with gr.Row():
        submit = gr.Button(value="Submit" )
        submit.click(lambda submit_fn :name , inputs=[name , editor1 , editor2])
        
demo.launch(debug=True)