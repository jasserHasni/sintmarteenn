import pexpect
import sys

VPS_IP = "51.195.40.176"
PASSWORD = "M1WFG1dUraw"
USER = "ubuntu"

def run_ssh(cmd):
    ssh_cmd = f'ssh -o StrictHostKeyChecking=no {USER}@{VPS_IP} "{cmd}"'
    child = pexpect.spawn(ssh_cmd)
    child.logfile = sys.stdout.buffer
    index = child.expect(['[pP]assword:', pexpect.EOF, pexpect.TIMEOUT], timeout=30)
    if index == 0:
        child.sendline(PASSWORD)
        child.expect(pexpect.EOF, timeout=30)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_ssh(sys.argv[1])
    else:
        run_ssh("ls -la /var/www/secretsmagazine")
