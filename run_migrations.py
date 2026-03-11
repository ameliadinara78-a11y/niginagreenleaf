import subprocess
import os

def run_cmd(cmd):
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    with open("migration_log.txt", "a", encoding="utf-8") as f:
        f.write(f"--- Command: {cmd} ---\n")
        f.write("STDOUT:\n")
        f.write(result.stdout)
        f.write("\nSTDERR:\n")
        f.write(result.stderr)
        f.write("\n\n")
    print(f"Finished: {cmd}")

if os.path.exists("migration_log.txt"):
    os.remove("migration_log.txt")

python_exe = os.path.join("venv", "Scripts", "python.exe")
run_cmd(f"{python_exe} manage.py makemigrations catalog")
run_cmd(f"{python_exe} manage.py makemigrations orders")
run_cmd(f"{python_exe} manage.py migrate")
