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
                    <span class="user-name"><i class="material-icons">&#xE7FF;</i> ${userName}</span>
                    <a href="/auth.php?mylogout=1" class="logout-link" rel="nofollow" style="margin-left: 10px; color: #ff4d4d;">
                        <i class="material-icons">&#xE879;</i> Sign out
                    </a>
                </div>
            `;
        });
    }
});
</script>
"""

def add_auth_js(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    if "auth.php?mylogout=1" in content:
        return # Already added
        
    if "</body>" in content:
        new_content = content.replace("</body>", auth_js + "\n</body>")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Added auth JS to {os.path.relpath(file_path, root_dir)}")

# Walk through all HTML files
for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith(".html"):
            add_auth_js(os.path.join(root, file))
