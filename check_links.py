import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

html_files = []
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            html_files.append(os.path.join(root, file))

broken_links = []

for html_file in html_files:
    with open(html_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Find all href="..."
    links = re.findall(r'href="([^"]+)"', content)
    
    for link in links:
        # Ignore external links
        if link.startswith("http") or link.startswith("//") or link.startswith("mailto:") or link.startswith("tel:"):
            continue
            
        # Ignore anchors
        if link.startswith("#"):
            continue
            
        # Strip query and hash
        base_link = link.split("?")[0].split("#")[0]
        
        if not base_link or base_link == "/":
            continue
            
        # Resolve path
        if base_link.startswith("/"):
            target_path = os.path.join(root_dir, base_link.lstrip("/"))
        else:
            target_path = os.path.normpath(os.path.join(os.path.dirname(html_file), base_link))
            
        # Check if file exists (with or without .html)
        if not (os.path.exists(target_path) or os.path.exists(target_path + ".html") or os.path.isdir(target_path)):
            broken_links.append((html_file, link, target_path))

for file, link, path in broken_links[:20]:
    print(f"Broken link in {os.path.basename(file)}: {link} -> {path}")

if len(broken_links) > 20:
    print(f"... and {len(broken_links) - 20} more")
else:
    print(f"Total broken links: {len(broken_links)}")
