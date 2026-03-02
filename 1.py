import fitz  # PyMuPDF
import os

pdf_path = "rithishmad.pdf"
output_path = "highlighted_output.pdf"

# Check file exists
if not os.path.exists(pdf_path):
    print("❌ File not found!")
    exit()

# User input
search_text = input("Enter text/code to search: ").strip()

# Open PDF
doc = fitz.open(pdf_path)

found = False

for page in doc:
    text_instances = page.search_for(search_text)

    for inst in text_instances:
        highlight = page.add_highlight_annot(inst)
        highlight.update()
        found = True

if found:
    doc.save(output_path)
    print("✅ Text detected and highlighted.")
    print(f"Check '{output_path}' in your folder.")
else:
    print("❌ Text not found in PDF.")

doc.close()