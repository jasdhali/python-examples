import gradio as gr

def greet(name, intensity):
    return f"Hello, {name}" + "!" * int(intensity)

demo = gr.Interface(
    fn=greet,
    inputs=["text", gr.Slider(1, 5, value=1)],
    outputs="text"
)

demo.launch()