import subprocess
import sys

sys.path.append("Webapp/Frontend")

def run_streamlit_app():

    try:
        command = [sys.executable, "-m", "streamlit", "run", "Webapp/Frontend/app.py"]

        print(f"Starting Streamlit app with command: {' '.join(command)}")

        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error occurred while running Streamlit app: {e}")
    except FileNotFoundError as e:
        print(f"Eror: 'streamlit' command not found. Nake sure Streamlit is installed: {e}")
        print("You can install Streamlit using 'pip install streamlit'.")

if __name__ == "__main__":
    run_streamlit_app()