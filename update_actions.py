import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

def update_form_actions(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Replace login/signup form actions
    # Pattern: action="https://sintmaartenmagazine.com/login?..." or action="https://sintmaartenmagazine.com/login"
    
    # First, handle registration form with create_account=1
    new_content = re.sub(
        r'action="https?://sintmaartenmagazine\.com/login\?create_account=1"',
        r'action="/auth.php?create_account=1"',
        content
    )
    
    # Then handle the main login form
    new_content = re.sub(
        r'action="https?://sintmaartenmagazine\.com/login(\?back=my-account)?"',
        r'action="/auth.php"',
        new_content
    )
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated form actions in {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            update_form_actions(os.path.join(root, file))
