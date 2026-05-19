import pexpect
import sys
import os
import subprocess

VPS_IP = "51.195.40.176"
PASSWORD = "M1WFG1dUraw"
USER = "ubuntu"

def run_ssh_command(cmd, timeout=300):
    ssh_cmd = f'ssh -o StrictHostKeyChecking=no {USER}@{VPS_IP} "{cmd}"'
    print(f"\n--- Running on VPS: {cmd} ---")
    child = pexpect.spawn(ssh_cmd)
    child.logfile = sys.stdout.buffer
    
    index = child.expect(['[pP]assword:', pexpect.EOF, pexpect.TIMEOUT], timeout=timeout)
    if index == 0:
        child.sendline(PASSWORD)
        child.expect(pexpect.EOF, timeout=timeout)
    elif index == 1:
        pass
    else:
        print("TIMEOUT waiting for SSH command response")
        return False
    return True

def scp_file(local_path, remote_path, timeout=300):
    scp_cmd = f'scp -o StrictHostKeyChecking=no {local_path} {USER}@{VPS_IP}:{remote_path}'
    print(f"\n--- Transferring: {local_path} -> {remote_path} ---")
    child = pexpect.spawn(scp_cmd)
    child.logfile = sys.stdout.buffer
    
    index = child.expect(['[pP]assword:', pexpect.EOF, pexpect.TIMEOUT], timeout=timeout)
    if index == 0:
        child.sendline(PASSWORD)
        child.expect(pexpect.EOF, timeout=timeout)
    elif index == 1:
        pass
    else:
        print("TIMEOUT waiting for SCP file transfer")
        return False
    return True

def deploy():
    local_workspace = "/home/jasser/Desktop/secretsmagazine/secretsmagazine"
    
    # 1. Compress local web copy
    print("Step 1: Compressing local web copy...")
    archive_path = os.path.join(local_workspace, "site_cleaned.tar.gz")
    if os.path.exists(archive_path):
        os.remove(archive_path)
        
    subprocess.run(
        ["tar", "-czf", "site_cleaned.tar.gz", "-C", "@sintmaartenmagazine.com : Copy", "."],
        cwd=local_workspace,
        check=True
    )
    print("Compressed successfully.")
    
    # 2. Transfer site archive and php files
    print("\nStep 2: Transferring updated files to the VPS...")
    if not scp_file(archive_path, "/var/www/secretsmagazine/site_cleaned.tar.gz", timeout=600):
        print("Failed to transfer site_cleaned.tar.gz.")
        sys.exit(1)
        
    auth_path = os.path.join(local_workspace, "auth.php")
    if not scp_file(auth_path, "/var/www/secretsmagazine/auth.php"):
        print("Failed to transfer auth.php.")
        sys.exit(1)
        
    my_account_path = os.path.join(local_workspace, "my-account.php")
    if not scp_file(my_account_path, "/var/www/secretsmagazine/my-account.php"):
        print("Failed to transfer my-account.php.")
        sys.exit(1)
        
    # 3. Extract and set permissions
    print("\nStep 3: Extracting files and setting permissions on the VPS...")
    extract_cmd = (
        "tar -xzf /var/www/secretsmagazine/site_cleaned.tar.gz -C /var/www/secretsmagazine/ && "
        "rm -f /var/www/secretsmagazine/site_cleaned.tar.gz"
    )
    if not run_ssh_command(extract_cmd):
        print("Failed to extract files on VPS.")
        sys.exit(1)
        
    # Make sure permissions are correct for webroot and sqlite db folder
    permissions_cmd = (
        "sudo mkdir -p /var/www/secretsmagazine/db && "
        "sudo chown -R ubuntu:www-data /var/www/secretsmagazine && "
        "sudo chmod -R 775 /var/www/secretsmagazine && "
        "sudo chown -R www-data:www-data /var/www/secretsmagazine/db && "
        "sudo chmod -R 775 /var/www/secretsmagazine/db"
    )
    if not run_ssh_command(permissions_cmd):
        print("Failed to set correct file permissions.")
        sys.exit(1)
        
    # 4. Reload Nginx and php-fpm
    print("\nStep 4: Reloading Nginx and PHP-FPM service...")
    reload_cmd = "sudo systemctl reload nginx && sudo systemctl restart php8.4-fpm"
    if not run_ssh_command(reload_cmd):
        print("Failed to reload service on VPS.")
        sys.exit(1)
        
    print("\n==============================================")
    print("DEPLOYMENT OF UPDATES COMPLETED SUCCESSFULLY!")
    print("==============================================")

if __name__ == "__main__":
    deploy()
