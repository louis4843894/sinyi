from docx import Document

doc = Document("口碑操作_QA整理_修改版 (1).docx")

# 提取所有段落
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text:
        print(f"{i}: {text}")
