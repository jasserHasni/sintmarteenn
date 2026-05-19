import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

html_files = []
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            html_files.append(os.path.join(root, file))

broken_assets = []

for html_file in html_files:
    with open(html_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Find all src="..." and href="..."
    links = re.findall(r'(?:src|href)="([^"]+)"', content)
    
    for link in links:
        # Ignore external links, anchors, etc.
        if link.startswith("http") or link.startswith("//") or link.startswith("mailto:") or link.startswith("tel:") or link.startswith("#"):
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
            
        # Check if file exists (with or without .html if it's a route)
        exists = os.path.exists(target_path) or os.path.isdir(target_path)
        if not exists and not base_link.endswith((".js", ".css", ".png", ".jpg", ".jpeg", ".gif", ".ico", ".svg")):
            # It might be a route
            exists = os.path.exists(target_path + ".html")
            
        if not exists:
            broken_assets.append((html_file, link, target_path))

for file, link, path in broken_assets[:20]:
    print(f"Broken in {os.path.basename(file)}: {link} -> {path}")

if len(broken_assets) > 20:
    print(f"... and {len(broken_assets) - 20} more")
else:
    print(f"Total broken assets/links: {len(broken_assets)}")
