import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

def clean_slider(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Extract the slider block
    slider_match = re.search(r'<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->.*?<!-- end module:ps_imageslider/views/templates/hook/slider.tpl -->', content, re.DOTALL)
    if not slider_match:
        return
    
    slider_html = slider_match.group(0)
    
    # Find all <li> items in the slider
    items = re.findall(r'<li class="carousel-item .*?</li>', slider_html, re.DOTALL)
    
    working_items = []
    for item in items:
        # Check if the image source is local or looks like it might work
        if 'src="/img/cms/' in item or 'src="img/cms/' in item:
            working_items.append(item)
    
    if not working_items:
        # If no local items, maybe keep the first one just in case?
        # But for now, let's assume we want to keep Mullet Bay
        return
        
    # Reconstruct the slider with only working items
    new_items_html = "\n".join(working_items)
    
    # Ensure the first item has the "active" class
    if 'active' not in working_items[0]:
        working_items[0] = working_items[0].replace('carousel-item ', 'carousel-item active ')
    
    new_items_html = "\n".join(working_items)
    
    # Replace the items in the slider
    new_slider_html = re.sub(r'<ul class="carousel-inner" role="listbox">.*?</ul>', f'<ul class="carousel-inner" role="listbox">\n{new_items_html}\n</ul>', slider_html, flags=re.DOTALL)
    
    # If only one item, remove navigation buttons
    if len(working_items) <= 1:
        new_slider_html = re.sub(r'<div class="direction".*?</div>', '', new_slider_html, flags=re.DOTALL)
    
    new_content = content.replace(slider_html, new_slider_html)
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Cleaned slider in {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            clean_slider(os.path.join(root, file))
