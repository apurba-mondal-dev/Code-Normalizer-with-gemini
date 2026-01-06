import gradio as gr
from normalizer import normalize_code_comments
from dotenv import load_dotenv  

load_dotenv()  

def process_file(uploaded_file):
    if uploaded_file is None:
        return "// Please upload a file first."
    
    try:
        # Read the file content
        with open(uploaded_file.name, 'r', encoding='utf-8') as f:
            source_code = f.read()
 
        # Call the Gemini normalizer
        return normalize_code_comments(source_code)
    except Exception as e:
        return f"Error reading file: {e}"

# Modern Gradio UI
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🚀 HOGN07: Gemini 2.0 Code Normalizer")
    with gr.Row():
        file_input = gr.File(label="Upload Source File", type="filepath")
        code_output = gr.Code(label="Processed Code", language="python")
    
    btn = gr.Button("✨ Normalize Comments", variant="primary")
    btn.click(fn=process_file, inputs=file_input, outputs=code_output)

if __name__ == "__main__":
    # Standard launch for local or Vercel use
    demo.launch()