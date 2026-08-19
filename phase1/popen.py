import os
import subprocess

process  = subprocess.Popen(
    'python -c "import time; [print(i, flush = True) or time.sleep(1) for i in range(5)]"',
    shell = True,
    stdout = subprocess.PIPE,
    stderr = subprocess.PIPE,
    text = True
)

# stdout, stderr = process.communicate()

# print("OUTPUT:")
# print(stdout)

# print("ERROR:")
# print(stderr)

# print("RETURN CODE:")
# print(process.returncode)

for line in process.stdout:
    print(f"Foundry :", line, end = "")

process.wait()