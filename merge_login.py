import os
import re

login_file = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy/login.html"
register_file = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy/login-create_account=1.html"

def merge_forms():
    with open(login_file, 'r', encoding='utf-8', errors='ignore') as f:
        login_content = f.read()
    
    with open(register_file, 'r', encoding='utf-8', errors='ignore') as f:
        register_content = f.read()

    # Extract the register form section
    register_form_match = re.search(r'<section class="register-form">.*?</section>', register_content, re.DOTALL)
    if not register_form_match:
        print("Could not find register form")
        return
    
    register_form_html = register_form_match.group(0)
    
    # Modify register form to remove "Already have an account?" link
    register_form_html = re.sub(r'<p>Already have an account?.*?</p>', '', register_form_html)

    # In login_content, find the section with id="content"
    # We want to replace the single column with a two-column row
    
    combined_html = f"""
    <div class="row">
        <div class="col-md-6">
            <div class="card card-block">
                <h3 class="h3">Log in to your account</h3>
                <section class="login-form">
                    {re.search(r'<form id="login-form".*?</form>', login_content, re.DOTALL).group(0)}
                </section>
            </div>
        </div>
        <div class="col-md-6">
            <div class="card card-block">
                <h3 class="h3">No account? Create one here</h3>
                {register_form_html}
            </div>
        </div>
    </div>
    """
    
    # Replace the existing content section in login_content
    # The pattern should match the entire section inside <section id="content" ...>
    pattern = r'<section id="content" class="page-content card card-block">.*?</section>'
    new_content = re.sub(pattern, combined_html, login_content, flags=re.DOTALL)
    
    # Also fix the double slider issue in login_content
    # Find the second slider and remove it
    sliders = re.findall(r'<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->.*?<!-- end module:ps_imageslider/views/templates/hook/slider.tpl -->', new_content, re.DOTALL)
    if len(sliders) > 1:
        # Keep only the first one
        first_slider = sliders[0]
        # Remove all sliders first
        temp_content = re.sub(r'<!-- begin module:ps_imageslider/views/templates/hook/slider.tpl -->.*?<!-- end module:ps_imageslider/views/templates/hook/slider.tpl -->', '', new_content, flags=re.DOTALL)
        # Put back the first one after the header
        new_content = temp_content.replace('</header>', '</header>\n' + first_slider, 1)

    with open(login_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    # Also update login-back=my-account.html and login-create_account=1.html to be redirects or mirrors
    # Actually, it's better to just copy the combined login.html to them.
    for other in ["login-back=my-account.html", "login-create_account=1.html"]:
        path = os.path.join(os.path.dirname(login_file), other)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {other}")

merge_forms()
