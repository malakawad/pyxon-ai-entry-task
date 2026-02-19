import gradio as gr
import PyPDF2
import docx

def process_file(file):
    ext = file.name.split('.')[-1].lower()
    text = ""
    if ext == "pdf":
        pdf = PyPDF2.PdfReader(file)
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    elif ext in ["docx", "doc"]:
        doc = docx.Document(file.name)
        for para in doc.paragraphs:
            text += para.text + "\n"
    elif ext == "txt":
        text = file.read().decode("utf-8")
    return text

demo = gr.Interface(
    fn=process_file,
    inputs=gr.File(label="Upload your PDF/DOCX/TXT"),
    outputs=gr.Textbox(label="Extracted Text", lines=20),
    title="Pyxon AI Document Demo"
)

demo.launch(share=True)