import subprocess
import os

def validate_code(code_text):
    temp_file_path = "output/temp_code.py"
    with open(temp_file_path, "w") as f:
        f.write(code_text)
    try:
        result = subprocess.run([
            "pylint", temp_file_path, "--disable=C0114,C0115,C0116"
        ], capture_output=True, text=True, timeout=5)
        return result.stdout if result.returncode != 0 else ""
    except Exception as e:
        return str(e)
    finally:
        if os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
            except Exception:
                pass
