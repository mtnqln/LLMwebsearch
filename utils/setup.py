from websocket import create_connection
import subprocess

def setup_webscrapper():
    try:
        ws = create_connection(url="ws://127.0.0.1:9222")
        print(f"Obscura connection succeded")
        ws.close()
    except:
        print(f"Obscura connection failed")
        print(f"Trying to start Obscura server ...")
        try:
            subprocess.Popen("./obscura serve --port 9222 --stealth",shell=True) 
        except Exception as e:
            raise RuntimeError(f"Failed to start Obscura server : {e}")