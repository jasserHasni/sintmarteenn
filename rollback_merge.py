import os
import re

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

# Original form patterns (reconstructed)
login_form_pattern = r'<section class="login-form">.*?</section>'
register_form_pattern = r'<section class="register-form">.*?</section>'

def rollback_merge():
    # I'll try to find the "two-column" row and split it back
    for filename in ["login.html", "login-create_account=1.html", "login-back=my-account.html"]:
        path = os.path.join(root_dir, filename)
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # Check if it's the merged version
        if 'col-md-6' in content and 'Log in to your account' in content:
            # Extract login form
            login_form = re.search(r'<section class="login-form">.*?</section>', content, re.DOTALL).group(0)
            # Extract register form
            register_form = re.search(r'<section class="register-form">.*?</section>', content, re.DOTALL).group(0)
            
            # Reconstruct content
            if "create_account=1" in filename:
                # Signup page
                new_form_content = f'<section id="content" class="page-content card card-block">\n{register_form}\n<p>Already have an account? <a href="login">Log in instead!</a></p>\n</section>'
            else:
                # Login page
                new_form_content = f'<section id="content" class="page-content card card-block">\n{login_form}\n<hr/><div class="no-account"><a href="login-create_account=1">No account? Create one here</a></div>\n</section>'
            
            # Replace the row with the original-style section
            new_content = re.sub(r'<div class="row">.*?<div class="col-md-6">.*?</div>.*?<div class="col-md-6">.*?</div>.*?</div>', new_form_content, content, flags=re.DOTALL)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Rolled back {filename}")

rollback_merge()
