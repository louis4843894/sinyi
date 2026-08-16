import zipfile
import xml.etree.ElementTree as ET

# DOCX is a ZIP file, extract it
docx_file = "口碑操作_QA整理_修改版 (1).docx"

with zipfile.ZipFile(docx_file, 'r') as zip_ref:
    # Read the document.xml
    xml_content = zip_ref.read('word/document.xml')
    
# Parse XML
root = ET.fromstring(xml_content)

# Define namespace
ns = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
}

# Extract all text from paragraphs
for para in root.findall('.//w:p', ns):
    text_elements = para.findall('.//w:t', ns)
    if text_elements:
        full_text = ''.join([t.text for t in text_elements if t.text])
        if full_text.strip():
            print(full_text.strip())
