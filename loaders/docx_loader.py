from docx import Document
def load_docx(file_path):
    doc=Document(file_path)
    text=""
    for para in doc.paragraph:
        text+=para.text+"\n"
    return text