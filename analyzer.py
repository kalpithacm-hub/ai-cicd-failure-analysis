import sys
print("=== AI FAILURE ANALYSIS ===")
try:
    with open("build.log", "r") as f:
        log = f.read()
except:
    log = ""
if not log:
    print("No build.log found, running app.py to get log...")
    import subprocess
    result = subprocess.run(["python3", "app.py"], capture_output=True, text=True)
    log = result.stdout + result.stderr
print("\n--- RAW LOG ---")
print(log)
print("\n--- AI ANALYSIS ---")
if "ZeroDivisionError" in log:
    print("REASON: Division by zero!")
    print("WHERE: In divide() function in app.py")
    print("FIX: Check if b == 0 before dividing.")
elif "ModuleNotFoundError" in log:
    print("REASON: Missing Python library!")
    print("FIX: Install it with pip install <library-name>")
elif "SyntaxError" in log:
    print("REASON: Syntax mistake in code!")
    print("FIX: Check brackets, colons, spelling near error line.")
elif "FileNotFoundError" in log:
    print("REASON: File not found!")
    print("FIX: Check file name and path is correct.")
elif "Error" in log or "error" in log:
    print("REASON: Build failed - see log above")
    print("FIX: Check last 5 lines of log for error line.")
else:
    print("BUILD PASSED - No failure found!")
print("\n=== ANALYSIS COMPLETE ===")
