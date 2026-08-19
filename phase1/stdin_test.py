import subprocess
process = subprocess.Popen(
    "python ask.py",
    shell = True,
    text = True,
    stdin = subprocess.PIPE,
    stdout = subprocess.PIPE,
    stderr = subprocess.STDOUT
)

process.stdin.write("Amit\n")
process.stdin.flush()
output = process.stdout.read()
print(output)
process.wait()
print(f"ReturnCode : {process.returncode}")