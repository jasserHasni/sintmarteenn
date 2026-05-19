import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

whatsapp_header = (
    'Call us: <a href="https://wa.me/17862174306" target="_blank" '
    'style="color: inherit; text-decoration: none; font-weight: 600;">'
    '<i class="fa fa-whatsapp" style="color: #25D366; margin-right: 5px;"></i>'
    '<span>+1 786 217 4306</span></a>'
)

whatsapp_footer = (
    '<p class="phone"><a href="https://wa.me/17862174306" target="_blank" '
    'style="color: inherit; text-decoration: none;">'
    '<strong> <em class="fa fa-whatsapp" style="color: #25D366; margin-right: 5px;"></em>&nbsp;&nbsp;<span>Phone: </span> </strong> '
    '<span>+1 786 217 4306</span></a></p>'
)

def make_whatsapp_clickable(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # 1. Match Call us: <span>+1 786 217 4306</span> or Call us: <span>+1 561 247 9101</span>
    pattern_header = r'Call us:\s*<span>\+1\s*(?:786\s*217\s*4306|561\s*247\s*9101)</span>'
    new_content = re.sub(pattern_header, whatsapp_header, content, flags=re.IGNORECASE)
    
    # 2. Match footer phone number with potential spaces / Unicode non-breaking spaces
    pattern_footer = (
        r'<p\s+class="phone">\s*<strong>\s*<em\s+class="fa\s+fa-phone"></em>\s*'
        r'(?:&nbsp;|\s)*<span>Phone:\s*</span>\s*</strong>\s*<span>\+1\s*(?:786\s*217\s*4306|561\s*247\s*9101)</span>\s*</p>'
    )
    new_content2 = re.sub(pattern_footer, whatsapp_footer, new_content, flags=re.IGNORECASE)
    
    if new_content2 != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content2)
        print(f"Updated contact links in {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            make_whatsapp_clickable(os.path.join(root, file))
