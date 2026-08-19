import subprocess

import os
# CWD = (os.getcwd())

# result = subprocess.run("dir", 
#                         shell = True,
#                         capture_output=True,
#                         text = True,
#                         cwd = "C:\\")

# print("OUTPUT : ")
# print(result.stdout)
# print("ERROR : ")
# print(result.stderr)
# print("RETURN CODE : ")
# print(result.returncode)

# print(os.environ.get("PATH"))

# env = os.environ.copy()
# env["FOUNDRY_NAME"] = "FoundryCLI"
# result = subprocess.run(
#     'python -c "import os; print(os.environ.get(\'FOUNDRY_NAME\'))"',
#     shell = True,
#     capture_output=True,
#     text = True,
#     env = env
# )

# print(result.stdout)

try:
    result = subprocess.run(
        "python -c \"import time; time.sleep(3); print('DONE')\"",
        shell = True,
        capture_output = True,
        text = True,
        timeout = 4
    )

    print(result.stdout)

except subprocess.TimeoutExpired:
    print("Command Time Out !")