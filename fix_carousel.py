import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

def fix_carousel_links(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Replace index#carousel with #carousel
    new_content = content.replace('href="index#carousel"', 'href="#carousel"')
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Fixed carousel links in {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            fix_carousel_links(os.path.join(root, file))
