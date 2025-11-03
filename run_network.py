import subprocess
import time

ports = [5000, 5001, 5002]

for port in ports:
    subprocess.Popen(["python", "blockchain_app.py", str(port)])
    time.sleep(1)

print("All blockchain nodes started!")
print("Nodes running on:")
for port in ports:
    print(f" - http://127.0.0.1:{port}")