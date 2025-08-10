import streamlit as st
import subprocess
import os
import tempfile

# Streamlit Page Config
st.set_page_config(page_title="Docker Task Runner (SSH)", layout="wide")
st.title("🐳 Docker Task Runner via SSH on RHEL9")

# Sidebar SSH Inputs
st.sidebar.header("🔐 SSH Credentials")
ip = st.sidebar.text_input("Enter Remote Host IP")
username = st.sidebar.text_input("Enter SSH Username")
ssh_check = st.sidebar.button("Check SSH Connection")

# SSH Connection Checker
def check_ssh_connection():
    try:
        result = subprocess.run(
            f"ssh {username}@{ip} echo connected",
            shell=True,
            capture_output=True,
            text=True,
            timeout=5
        )
        return "connected" in result.stdout.lower()
    except Exception:
        return False

# Global SSH check
if ip and username:
    if check_ssh_connection():
        st.success(f"✅ SSH connected to {username}@{ip}")
    else:
        st.error("❌ SSH connection failed. Make sure VM is up and SSH is accessible.")
else:
    st.warning("⚠️ Please enter SSH IP and Username in the sidebar.")

# SSH Command Utility
def run_ssh_command(cmd):
    if not ip or not username:
        return "❌ Please enter SSH IP and Username in the sidebar."
    ssh_command = f"ssh {username}@{ip} {cmd}"
    return subprocess.getoutput(ssh_command)

# Docker command executor on SSH
def run_remote_docker_command(command):
    try:
        full_command = f"ssh {username}@{ip} \"{command}\""
        result = subprocess.run(full_command, shell=True, capture_output=True, text=True)
        st.code(result.stdout)
        if result.stderr:
            st.error(result.stderr)
    except Exception as e:
        st.error(str(e))

# Tab UI
st.divider()
tab1, tab2 = st.tabs([
    "Linear Regression", "Docker_menu" ])

with tab1:
    st.subheader("📈 Linear Regression inside Docker")

    if st.button("Run LR Model"):
#         with tempfile.TemporaryDirectory() as tmpdir:
#             dockerfile = """
#             FROM python:3.10
#             WORKDIR /app
#             COPY model.py . 
#             RUN pip install pandas scikit-learn
#             CMD ["python", "model.py"]
#             """
#             model_code = """
# import pandas as pd
# from sklearn.linear_model import LinearRegression

# X = pd.DataFrame({'x': [1, 2, 3, 4]})
# y = pd.Series([2, 4, 6, 8])
# model = LinearRegression().fit(X, y)

# with open("output.txt", "w") as f:
#     f.write(f"Coefficient: {model.coef_[0]}\\n")
#     f.write(f"Intercept: {model.intercept_}\\n")
#     f.write(f"Prediction for x=5: {model.predict([[5]])[0]}\\n")
# """
#             # Write Dockerfile and model.py locally
#             with open(os.path.join(tmpdir, "Dockerfile"), "w") as f: f.write(dockerfile)
#             with open(os.path.join(tmpdir, "model.py"), "w") as f: f.write(model_code)

            # Create folder on remote and copy files
            # run_ssh_command("mkdir -p /tmp/lr/")
            # os.system(f"scp -r {tmpdir}/* {username}@{ip}:/tmp/lr/")

            # Run Docker container on remote
            # cd /tmp/lr && docker build -t lr_model . &&
            run_remote_docker_command("docker run --rm -v /tmp/lr:/app lr_model")

            # Pull output.txt from remote
            os.system(f"scp {username}@{ip}:/tmp/lr/output.txt ./output_lr.txt")

            # Read and display output in app
            if os.path.exists("output_lr.txt"):
                with open("output_lr.txt", "r") as f:
                    st.success("✅ Model Output:")
                    st.code(f.read())
            else:
                st.error("❌ Failed to retrieve model output.")


with tab2:
    st.title("🐳 Remote Docker Control Panel (via SSH)")
    st.markdown("---")

    # Docker Actions
    actions = [
        "Run Docker Image",
        "Stop Container",
        "Remove Container",
        "Start Container",
        "List Docker Images",
        "List All Containers",
        "Pull Docker Image"
    ]

    choice = st.selectbox("Select Docker Action", actions)

    if choice == "Run Docker Image":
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


