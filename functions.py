from IPython.display import display, Markdown
import markdown2
from weasyprint import HTML

def convert_md_to_pdf(file_md, file_pdf):
  text_md = load_markdown(file_md)
  if text_md is not None:
    html_body = markdown2.markdown(text_md)
    style_css = """
    <style>
        body {
            font-family: Arial, Helvetica, sans-serif;
            font-size: 12pt;
            line-height: 1.5;
        }
    </style>
    """
    full_html = f"<html><head>{style_css}</head>{html_body}</html>"
    HTML(string=full_html).write_pdf(file_pdf)

def load_markdown(file_path):
  try:
    with open(file_path, 'r', encoding='utf-8') as file:
      content = file.read()
      content = content.replace("```markdown", "").replace("```", "")
      return content
  except Exception as e:
    print(f"Erro ao carregar o arquivo: {str(e)}")
    return None
  
def display_markdown(content):
  return display(Markdown(content))


#display_markdown(load_markdown('relatorio_local.md'))