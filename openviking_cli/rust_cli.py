"""ov  Python 


1.  execv
2. 
3. 
4. 


- Python  +  30-50ms
-  execv  Rust 

Rust CLI 
- 
- GitHub Releases 
- cargo install
- 
"""

import os
import subprocess
import sys
from pathlib import Path
from shutil import which


def _exec_binary(binary: str, argv: list[str]) -> None:
    """Execute a binary, replacing the current process on Unix.

    On Windows, ``os.execv`` does not truly replace the process  CPython's
    MSVC implementation spawns a child process instead.  This breaks console
    handle inheritance and prevents the Rust TUI from receiving keyboard
    input (see #587).  We use ``subprocess.call`` on Windows to work around
    this.
    """
    if sys.platform == "win32":
        sys.exit(subprocess.call([binary] + argv))
    else:
        os.execv(binary, [binary] + argv)


def main():
    """
     ov 

    
    0. Python-native doctor
    1. ./target/release/ov
    2. Wheel {package_dir}/openviking/bin/ov
    3. PATH  ov
    """
    # 0. Python-native subcommands (no Rust binary needed)
    if len(sys.argv) > 1 and sys.argv[1] == "doctor":
        from openviking_cli.doctor import main as doctor_main

        sys.exit(doctor_main())
    try:
        # __file__ is openviking_cli/rust_cli.py, so parent is openviking_cli directory
        dev_binary = Path(__file__).parent.parent / "target" / "release" / "ov"
        if dev_binary.exists() and os.access(dev_binary, os.X_OK):
            _exec_binary(str(dev_binary), sys.argv[1:])
    except Exception:
        pass

    try:
        # __file__ is openviking_cli/rust_cli.py, so parent is openviking_cli directory
        package_dir = Path(__file__).parent.parent / "openviking"
        package_bin = package_dir / "bin"
        for binary_name in ["ov", "ov.exe"]:
            binary = package_bin / binary_name
            if binary.exists() and os.access(binary, os.X_OK):
                _exec_binary(str(binary), sys.argv[1:])
    except Exception:
        pass

    path_binary = which("ov")
    if path_binary:
        try:
            candidate_path = Path(path_binary).resolve()
            with open(candidate_path, "rb") as f:
                first_bytes = f.read(2)
            # Skip if it starts with #! (shebang, likely Python script)
            if first_bytes != b"#!":
                _exec_binary(path_binary, sys.argv[1:])
        except Exception:
            pass

    print(
        """:  ov 

        

        1.  wheel
   pip install openviking --upgrade --force-reinstall

        2.  Python 
   curl -fsSL https://raw.githubusercontent.com/volcengine/OpenViking/main/crates/ov_cli/install.sh | bash

        3.  GitHub Releases  Python 
   https://github.com/volcengine/OpenViking/releases

        4.  Python 
   cargo install --git https://github.com/volcengine/OpenViking ov_cli""",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
