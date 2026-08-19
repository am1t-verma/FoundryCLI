import sys
import time

print("Normal output", flush=True)

time.sleep(1)

print("Something went wrong!", file=sys.stderr, flush=True)

# time.sleep(1)

print("Normal output again", flush=True)
sys.exit(1)