import os, json, re

INPUT_DIR = "txt_books"
OUTPUT_FILE = "corpus.json"

corpus = []

def split_sentences(text):
    # 简单分句，兼容英文中文
    return [s.strip() for s in re.split(r'(?<=[。！？.!?])\s+', text) if len(s.strip())>10]

for filename in os.listdir(INPUT_DIR):
    if filename.endswith(".txt"):
        title = os.path.splitext(filename)[0]
        path = os.path.join(INPUT_DIR, filename)
        with open(path,"r",encoding="utf-8",errors="ignore") as f:
            full_text = f.read()
        sentences = split_sentences(full_text)
        corpus.append({
            "title": title,
            "full_text": full_text,
            "sentences": sentences
        })

with open(OUTPUT_FILE,"w",encoding="utf-8") as f:
    json.dump(corpus,f,ensure_ascii=False,indent=2)

print(f"✅ 已生成 {OUTPUT_FILE}, 共 {len(corpus)} 本书")
