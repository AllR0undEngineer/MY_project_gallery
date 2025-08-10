import streamlit as st
import subprocess

st.set_page_config(page_title="Remote Linux Control Panel", layout="centered")
st.title("🖥️ Remote Linux Control Panel (via SSH)")
st.markdown("---")

# Sidebar: SSH Credentials
st.sidebar.header("🔐 SSH Credentials")
ip = st.sidebar.text_input("Remote Host IP", placeholder="e.g. 192.168.1.10")
username = st.sidebar.text_input("SSH Username", placeholder="e.g. root")

# Check SSH Connection
def check_ssh_connection():
    if not ip or not username:
        return False, "⚠️ Enter SSH IP and Username above."
    test_cmd = f"ssh -o ConnectTimeout=3 {username}@{ip} echo connected"
    try:
        result = subprocess.getoutput(test_cmd)
        return ("connected" in result.lower(), "✅ Connected" if "connected" in result.lower() else "❌ Connection Failed")
    except Exception as e:
        return False, f"❌ Error: {e}"

# Run SSH Command
def run_ssh_command(cmd):
    if not ip or not username:
        return "❌ Please enter SSH IP and Username in the sidebar."
    ssh_command = f"ssh {username}@{ip} {cmd}"
    return subprocess.getoutput(ssh_command)

# Show connection status
connected, status_message = check_ssh_connection()
st.sidebar.markdown(f"**Status:** {status_message}")

# Command options
actions = [
    # Docker commands
    "Run Docker Image", "Stop Container", "Remove Container", "Start Container",
    "List Docker Images", "List All Containers", "Pull Docker Image",

    # System info
    "SHOW DATE", "SHOW CALANDER", "Check Uptime", "Show Current User",
    "Disk Usage", "RAM Usage", "CPU Info", "Check Firewalld Status", "Check Active Services",

    # Package management
    "INSTALL LIBRARIES/FILES", "Search Package (dnf)", "Remove Package (dnf)",
    "List Installed Packages", "Update System",

    # User/session
    "Who is Logged In", "Last Logins", "Current TTY Sessions", "Login History",
    "Create User", "Delete User",

    # Logs
    "Tail System Log", "Tail DNF Log",

    # Networking
    "Show IP Address", "Check Internet Connection", "Show Active Connections",

    # Filesystem
    "LIST ALL FILES", "Check Mounted Drives",

    # System control
    "Reboot System"
]

# Select Action
choice = st.selectbox("🛠️ Select Command", actions)

# Only proceed if connected
if connected:

    if choice == "INSTALL LIBRARIES/FILES":
        package = st.text_input("Enter Package Name (e.g. httpd)")
        if st.button("Install"):
            output = run_ssh_command(f"sudo dnf install -y {package}")
            st.code(output)

    elif choice == "Search Package (dnf)":
        package = st.text_input("Enter package to search")
        if st.button("Search"):
            output = run_ssh_command(f"dnf search {package}")
            st.code(output)

    elif choice == "Remove Package (dnf)":
        package = st.text_input("Enter package to remove")
        if st.button("Remove"):
            output = run_ssh_command(f"sudo dnf remove -y {package}")
            st.code(output)

    elif choice == "List Installed Packages":
        if st.button("List Packages"):
            output = run_ssh_command("rpm -qa | sort")
            st.code(output)

    elif choice == "Update System":
        if st.button("Update System"):
            output = run_ssh_command("sudo dnf update -y")
            st.code(output)

    elif choice == "Who is Logged In":
        if st.button("Check Users"):
            output = run_ssh_command("who")
            st.code(output)

    elif choice == "Last Logins":
        if st.button("Last Logins"):
            output = run_ssh_command("last -a | head -n 10")
            st.code(output)

    elif choice == "Login History":
        if st.button("Login History"):
            output = run_ssh_command("lastlog | head -n 20")
            st.code(output)

    elif choice == "Current TTY Sessions":
        if st.button("TTY Sessions"):
            output = run_ssh_command("w")
            st.code(output)

    elif choice == "Create User":
        new_user = st.text_input("Enter New Username")
        if st.button("Create User"):
            output = run_ssh_command(f"sudo useradd {new_user}")
            st.code(output)

    elif choice == "Delete User":
        del_user = st.text_input("Enter Username to Delete")
        if st.button("Delete User"):
            output = run_ssh_command(f"sudo userdel -r {del_user}")
            st.code(output)

    elif choice == "Tail System Log":
        if st.button("View /var/log/messages"):
            output = run_ssh_command("sudo tail -n 20 /var/log/messages")
            st.code(output)

    elif choice == "Tail DNF Log":
        if st.button("View DNF Log"):
            output = run_ssh_command("sudo tail -n 20 /var/log/dnf.log")
            st.code(output)

    elif choice == "Show IP Address":
        if st.button("Show IP"):
            output = run_ssh_command("ip addr show")
            st.code(output)

    elif choice == "Check Internet Connection":
        if st.button("Ping Google"):
            output = run_ssh_command("ping -c 4 google.com")
            st.code(output)

    elif choice == "Show Active Connections":
        if st.button("Netstat Output"):
            output = run_ssh_command("ss -tuln")
            st.code(output)

    elif choice == "Check Mounted Drives":
        if st.button("Mounted Drives"):
            output = run_ssh_command("df -Th")
            st.code(output)

    elif choice == "LIST ALL FILES":
        path = st.text_input("Enter Path to List Files", "/")
        if st.button("List Files"):
            output = run_ssh_command(f"ls -lh {path}")
            st.code(output)

    elif choice == "SHOW CALANDER":
        if st.button("Show Calendar"):
            output = run_ssh_command("cal")
            st.code(output)

    elif choice == "SHOW DATE":
        if st.button("Show Date"):
            output = run_ssh_command("date")
            st.code(output)

    elif choice == "Check Uptime":
        if st.button("Uptime"):
            output = run_ssh_command("uptime")
            st.code(output)

    elif choice == "Show Current User":
        if st.button("Current User"):
            output = run_ssh_command("whoami")
            st.code(output)

    elif choice == "Disk Usage":
        if st.button("Disk Info"):
            output = run_ssh_command("df -h")
            st.code(output)

    elif choice == "RAM Usage":
        if st.button("Memory Info"):
            output = run_ssh_command("free -h")
            st.code(output)

    elif choice == "CPU Info":
        if st.button("CPU Info"):
            output = run_ssh_command("lscpu")
            st.code(output)

    elif choice == "Check Firewalld Status":
        if st.button("Firewall Status"):
            output = run_ssh_command("sudo systemctl status firewalld")
            st.code(output)

    elif choice == "Check Active Services":
        if st.button("Running Services"):
            output = run_ssh_command("systemctl list-units --type=service --state=running")
            st.code(output)

    elif choice == "Reboot System":
        if st.button("Reboot Now"):
            output = run_ssh_command("sudo reboot")
            st.code(output)

    # Docker commands
    elif choice == "Run Docker Image":
        image = st.text_input("Enter Image Name (e.g. ubuntu)")
        name = st.text_input("Enter Container Name")
        if st.button("Run Container"):
            output = run_ssh_command(f"docker run -dit --name {name} {image}")
            st.code(output)

    elif choice == "Stop Container":
        name = st.text_input("Enter Container Name to Stop")
        if st.button("Stop Container"):
            output = run_ssh_command(f"docker stop {name}")
            st.code(output)

    elif choice == "Remove Container":
        name = st.text_input("Enter Container Name to Remove")
        if st.button("Remove Container"):
            output = run_ssh_command(f"docker rm -f {name}")
            st.code(output)

    elif choice == "Start Container":
        name = st.text_input("Enter Container Name to Start")
        if st.button("Start Container"):
            output = run_ssh_command(f"docker start {name}")
            st.code(output)

    elif choice == "List Docker Images":
        if st.button("Show Images"):
            output = run_ssh_command("docker images")
            st.code(output)

    elif choice == "List All Containers":
        if st.button("Show Containers"):
            output = run_ssh_command("docker ps -a")
            st.code(output)

    elif choice == "Pull Docker Image":
        image = st.text_input("Enter Image to Pull (e.g. python:3.10)")
        if st.button("Pull Image"):
            output = run_ssh_command(f"docker pull {image}")
            st.code(output)

else:
    st.warning("⚠️ SSH Connection not established. Please check the IP and username.")
