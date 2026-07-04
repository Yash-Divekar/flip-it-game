import gradio as gr
import subprocess
import sys
import io

question_no = 0
user_lang = None
ex_lang = None

def execute_code(code, language):
    result = ""

    if language == "python":
        try:
            # Redirect stdout to capture the output
            original_stdout = sys.stdout
            sys.stdout = io.StringIO()

            exec(code)

            # Get the captured output and reset stdout
            result = sys.stdout.getvalue()
            sys.stdout = original_stdout
        except Exception as e:
            result = f"Error: {str(e)}"

    elif language == "cpp":
        with open("temp.cpp", "w") as file:
            file.write(code)

        try:
            subprocess.run(["g++", "temp.cpp", "-o", "temp.out"], check=True, capture_output=True)
            result = subprocess.run(["./temp.out"], check=True, capture_output=True, text=True).stdout
        except subprocess.CalledProcessError as e:
            result = f"Compilation Error: {e.stderr}"

    elif language == "java":
        with open("temp.java", "w") as file:
            file.write(code)

        try:
            subprocess.run(["javac", "temp.java"], check=True, capture_output=True)
            result = subprocess.run(["java", "temp"], check=True, capture_output=True, text=True).stdout
        except subprocess.CalledProcessError as e:
            result = f"Compilation or Execution Error: {e.stderr}"

    return result


def next_que(_, in_editer, output):
    global question_no
    
    print(f"{ex_lang=} \t {user_lang=}")
        
    print(f"{question_no=}")
    question_no += 1

    return question_no


question = ""

user_lang = None
ex_lang = None

with gr.Blocks() as demo:
    with gr.Row():
        with gr.Column(scale=1):
            gr.Text(lines=1, placeholder="Enter Your Name", label="Name", show_label=True)
        with gr.Column(scale=2):
            gr.Label("Flip It")
        with gr.Column(scale=1):
            pass

    with gr.Row():
        with gr.Column(scale=1):
            lang1 = gr.Dropdown(["Python", "Java", "CPP"], label="Language" )
            print(lang1.value)
            ex_editer = gr.Code(value="Print('hello world')", lines=25, language=ex_lang , interactive=False)

        with gr.Column(scale=1):
            lang2 = gr.Dropdown(["Python", "Java", "CPP"], label="Input Language")
            in_editer = gr.Code(lines=15, language=user_lang, interactive=True)
            output = gr.TextArea(lines=10)

    with gr.Row():
        clear = gr.ClearButton(in_editer)
        execute = gr.Button(value="Run", variant='primary')
        execute.click(execute_code, inputs=[in_editer, lang2], outputs=output)
        next_button = gr.Button("Next")
        next_button.click(next_que, inputs=[in_editer, output])

demo.launch(share=True, debug=True)
