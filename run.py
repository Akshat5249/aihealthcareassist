import os
import sys
import subprocess
import socket
import time

def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('localhost', port)) == 0

def kill_process_on_port(port):
    try:
        if sys.platform == "win32":
            # Windows command to kill process on port
            command = f"for /f \"tokens=5\" %a in ('netstat -aon ^| findstr :{port}') do taskkill /f /pid %a"
            subprocess.run(command, shell=True, check=False)
        else:
            # Mac/Linux command to kill process on port
            command = f"lsof -ti:{port} | xargs kill -9"
            subprocess.run(command, shell=True, check=False)
        print(f"Successfully cleared port {port}")
        time.sleep(1) # Wait a second for OS to release port
    except Exception as e:
        print(f"Note: Could not kill process on port {port}: {e}")

def main():
    port = int(os.getenv("PORT", 5002))
    
    print(f"--- Starting ezyZip Health ---")
    
    if is_port_in_use(port):
        print(f"Port {port} is in use. Attempting to clear it...")
        kill_process_on_port(port)
    
    print(f"Launching application on http://localhost:{port}...")
    
    try:
        # Determine python executable
        python_exe = sys.executable
        
        # Start the app
        subprocess.run([python_exe, "app.py"])
    except KeyboardInterrupt:
        print("\nStopping application...")
    except Exception as e:
        print(f"Error launching application: {e}")

if __name__ == "__main__":
    main()
