import threading
import os
import typer
import subprocess
from dataclasses import dataclass
app = typer.Typer()
run_app = typer.Typer()

@app.callback()
def main():
    print(f"Foundry is starting ...")

# Get Foundry version 
@app.command(help = "Get Current Version FoundryCLI")
def version():
    print("FoundryCLI v0.1.0")

# Result returned by our shell execution engine
@dataclass
class CommandResult:
    command : str
    stdout : str
    stderr : str
    returncode : int
    timed_out : bool
    cwd : str | None

# Shell execution engine
def run_command(
    command: str,
    cwd: str | None = None,
    timeout: int = 30,
    verbose: bool = False,
):

    if verbose:
        print(f"[Foundry] Running: {command}")

        if cwd:
            print(f"[Foundry] Working directory: {cwd}")

        print(f"[Foundry] Timeout: {timeout}s")

    env = os.environ.copy()

    process = subprocess.Popen(
        command,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=cwd,
        env=env,
    )

    stdout_lines = []
    stderr_lines = []

    # Read stdout
    def read_stdout():
        for line in process.stdout:
            print(line, end="")
            stdout_lines.append(line)

    # Read stderr
    def read_stderr():
        for line in process.stderr:
            print(line, end="")
            stderr_lines.append(line)

    stdout_thread = threading.Thread(
        target=read_stdout
    )

    stderr_thread = threading.Thread(
        target=read_stderr
    )

    stdout_thread.start()
    stderr_thread.start()

    timed_out = False

    try:
        process.wait(timeout=timeout)

    except subprocess.TimeoutExpired:

        timed_out = True

        print(
            f"\n[Foundry] Command timed out "
            f"after {timeout} seconds."
        )

        subprocess.run(
            [
                "taskkill",
                "/F",
                "/T",
                "/PID",
                str(process.pid),
            ],
            capture_output=True,
            text=True,
        )

        process.wait()

    stdout_thread.join()
    stderr_thread.join()

    return CommandResult(
        command=command,
        stdout="".join(stdout_lines),
        stderr="".join(stderr_lines),
        returncode=process.returncode,
        timed_out=timed_out,
        cwd=cwd,
    )


# CLI command run
@app.command(help = "Run a shell command")
def run(
    command : str,
    cwd : str = typer.Option(None, help = "Directory where command runs."),
    timeout : int = typer.Option(30, help = "Maximum execution time in sec."),
    verbose : bool = typer.Option(False, help = "Show detailed execution information.")
):
    result = run_command(
        command = command,
        cwd = cwd,
        timeout = timeout,
        verbose = verbose
    )
    print(f"\nRetrun code : {result.returncode}")

    # return f"ReturnCode : {process.returncode}"

if __name__ == "__main__":
    app()

