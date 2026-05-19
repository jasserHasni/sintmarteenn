import os

root_dir = "/home/jasser/Desktop/secretsmagazine/secretsmagazine/@sintmaartenmagazine.com : Copy"

auth_js = """
<script>
document.addEventListener("DOMContentLoaded", function() {
    function getCookie(name) {
        let value = "; " + document.cookie;
        let parts = value.split("; " + name + "=");
        if (parts.length == 2) return parts.pop().split(";").shift();
    }

    let userName = getCookie("user_name");
    if (userName) {
        let userInfoBlocks = document.querySelectorAll("#_desktop_user_info, #_mobile_user_info");
        userInfoBlocks.forEach(block => {
            block.innerHTML = `
                <div class="user-info">
                    <a href="/my-account" class="user-name" style="color: #333; font-weight: 600;">
                        <i class="material-icons">&#xE7FF;</i> ${userName}
                    </a>
                    <a href="/auth.php?mylogout=1" class="logout-link" rel="nofollow" style="margin-left: 15px; color: #ff4d4d;">
                        <i class="material-icons">&#xE879;</i> Sign out
                    </a>
                </div>
            `;
        });
    }
});
</script>
"""

def update_auth_js(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    # Find existing script and replace it
    if '<a href="/my-account"' in content:
        return # Already updated
        
    if '<script>' in content and 'getCookie("user_name")' in content:
        # Regex to find the entire old script block
        pattern = r'<script>.*?document\.addEventListener\("DOMContentLoaded", function\(\) \{.*?getCookie\("user_name"\).*?<\/script>'
        new_content = re.sub(pattern, auth_js, content, flags=re.DOTALL)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated Auth JS in {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
import re
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            update_auth_js(os.path.join(root, file))
