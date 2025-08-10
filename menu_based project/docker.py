import streamlit as st
import subprocess
import os
import tempfile

# Streamlit Page Config
st.set_page_config(page_title="Docker Task Runner (SSH)", layout="wide")
st.title("🐳 Docker Task Runner via SSH on RHEL9")

# Sidebar SSH Inputs
st.sidebar.header("🔐 SSH Configuration")
ssh_ip = st.sidebar.text_input("SSH IP Address (RHEL VM)", value="192.168.0.100")
ssh_user = st.sidebar.text_input("Username", value="root")
ssh_key = st.sidebar.text_input("Path to SSH Private Key", value="~/.ssh/id_rsa")
ssh_check = st.sidebar.button("🔗 Check SSH Connection")

ssh_prefix = f"ssh -i {ssh_key} {ssh_user}@{ssh_ip}"

# SSH Connection Checker
def check_ssh_connection():
    try:
        result = subprocess.run(
            f"{ssh_prefix} echo connected",
            shell=True,
            capture_output=True,
            text=True,
            timeout=5
        )
        return "connected" in result.stdout.lower()
    except Exception:
        return False

if ssh_check:
    if check_ssh_connection():
        st.success(f"✅ SSH connected to {ssh_user}@{ssh_ip}")
    else:
        st.error("❌ SSH connection failed. Make sure VM is up and SSH is accessible.")

# Docker command executor on SSH
def run_remote_docker_command(command):
    try:
        full_command = f"{ssh_prefix} \"{command}\""
        result = subprocess.run(full_command, shell=True, capture_output=True, text=True)
        st.code(result.stdout)
        if result.stderr:
            st.error(result.stderr)
    except Exception as e:
        st.error(str(e))

# Tab UI
st.divider()
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "Linear Regression", "Flask App", "Menu Project", "Docker-in-Docker",
    "Firefox GUI", "VLC GUI", "Apache Server"])

with tab1:
    st.subheader("📈 Linear Regression inside Docker")
    if st.button("Run LR Model"):
        with tempfile.TemporaryDirectory() as tmpdir:
            dockerfile = """
            FROM python:3.10
            WORKDIR /app
            COPY model.py .
            RUN pip install pandas scikit-learn
            CMD [\"python\", \"model.py\"]
            """
            model_code = """
            import pandas as pd
            from sklearn.linear_model import LinearRegression
            X = pd.DataFrame({'x': [1, 2, 3, 4]})
            y = pd.Series([2, 4, 6, 8])
            model = LinearRegression().fit(X, y)
            print(\"Coefficient:\", model.coef_)
            """
            with open(os.path.join(tmpdir, "Dockerfile"), "w") as f: f.write(dockerfile)
            with open(os.path.join(tmpdir, "model.py"), "w") as f: f.write(model_code)
            os.system(f"scp -r -i {ssh_key} {tmpdir}/* {ssh_user}@{ssh_ip}:/tmp/lr/")
            run_remote_docker_command("cd /tmp/lr && docker build -t lr_model . && docker run --rm lr_model")

with tab2:
    st.subheader("🌐 Flask App inside Docker")
    if st.button("Start Flask App"):
        flask_dockerfile = """
        FROM python:3.10
        WORKDIR /app
        COPY app.py .
        RUN pip install flask
        EXPOSE 5000
        CMD [\"flask\", \"run\", \"--host=0.0.0.0\"]
        """
        flask_code = """
        from flask import Flask
        app = Flask(__name__)

        @app.route('/')
        def home():
            return \"Hello from Flask in Docker!\"
        """
        with tempfile.TemporaryDirectory() as tmpdir:
            with open(os.path.join(tmpdir, "Dockerfile"), "w") as f: f.write(flask_dockerfile)
            with open(os.path.join(tmpdir, "app.py"), "w") as f: f.write(flask_code)
            os.system(f"scp -r -i {ssh_key} {tmpdir}/* {ssh_user}@{ssh_ip}:/tmp/flask/")
            run_remote_docker_command("cd /tmp/flask && docker build -t flask_app . && docker run -d -p 5000:5000 flask_app")

with tab3:
    st.subheader("📜 Menu CLI Python App in Docker")
    if st.button("Run Menu App"):
        menu_dockerfile = """
        FROM python:3.10
        WORKDIR /app
        COPY menu.py .
        CMD [\"python\", \"menu.py\"]
        """
        menu_code = """
        def main():
            while True:
                print(\"1. Hello\\n2. Exit\")
                ch = input(\"Enter choice: \")
                if ch == '1': print(\"Hello User\")
                elif ch == '2': break
        if __name__ == '__main__': main()
        """
        with tempfile.TemporaryDirectory() as tmpdir:
            with open(os.path.join(tmpdir, "Dockerfile"), "w") as f: f.write(menu_dockerfile)
            with open(os.path.join(tmpdir, "menu.py"), "w") as f: f.write(menu_code)
            os.system(f"scp -r -i {ssh_key} {tmpdir}/* {ssh_user}@{ssh_ip}:/tmp/menu/")
            run_remote_docker_command("cd /tmp/menu && docker build -t menu_app . && docker run -it --rm menu_app")

with tab4:
    st.subheader("🐳 Docker-in-Docker (DIND)")
    if st.button("Run DIND"):
        run_remote_docker_command("docker run --privileged -d --name dind_test docker:dind")

with tab5:
    st.subheader("🦊 Firefox Browser in Docker (needs X11)")
    if st.button("Run Firefox"):
        run_remote_docker_command("docker run -d --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix jlesage/firefox")

with tab6:
    st.subheader("🎞️ VLC Media Player in Docker (needs X11)")
    if st.button("Run VLC"):
        run_remote_docker_command("docker run -d --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix jlesage/vlc")

with tab7:
    st.subheader("🌐 Apache Web Server")
    if st.button("Start Apache"):
        apache_dockerfile = """
        FROM httpd:latest
        COPY ./index.html /usr/local/apache2/htdocs/index.html
        """
        index_html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Apache Test</title>
        </head>
        <body>
            <h1>Apache Server is Running Inside Docker!</h1>
        </body>
        </html>
        """
        with tempfile.TemporaryDirectory() as tmpdir:
            with open(os.path.join(tmpdir, "Dockerfile"), "w") as f: f.write(apache_dockerfile)
            with open(os.path.join(tmpdir, "index.html"), "w") as f: f.write(index_html)
            os.system(f"scp -r -i {ssh_key} {tmpdir}/* {ssh_user}@{ssh_ip}:/tmp/apache/")
            run_remote_docker_command("cd /tmp/apache && docker build -t apache_test . && docker run -dit --name apache-server -p 8080:80 apache_test")
