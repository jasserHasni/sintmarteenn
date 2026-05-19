import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

# Extract slider HTML from index.html
index_path = os.path.join(root_dir, "index.html")
with open(index_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Slider is from line 253 to 381 (1-indexed)
slider_html_lines = lines[252:381]
slider_html = "".join(slider_html_lines)

# Make paths absolute in the slider
slider_html = slider_html.replace('src="img/cms/', 'src="/img/cms/')

def insert_slider(file_path):
    if os.path.basename(file_path) == "index.html":
        return
        
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    if "image-slider-block" in content:
        return # Already has a slider
        
    # Insert after </header>
    if "</header>" in content:
        new_content = content.replace("</header>", "</header>\n" + slider_html)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Added slider to {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            insert_slider(os.path.join(root, file))
