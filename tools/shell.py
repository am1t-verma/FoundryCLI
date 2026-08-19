import subprocess
def run_command(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        shell = True
    )

    return {
        "output" : result.stdout,
        "error" : result.stderr,
        "returncode" : result.returncode
    }