"""Offline SGL animation router. Run with python -I install.py."""
import hashlib
import os
from pathlib import Path
import stat
import tempfile

NAME = "sgl-animation-studio"
PIN = "4d83b6e633d495570e97acfd4195dc9b97e09cc249375fc2b1f042d666be441d"


def check_path(path):
    if not path.is_absolute() or ".." in path.parts:
        raise ValueError(path)
    for part in [*reversed(path.parents), path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
            raise ValueError(f"Refusing redirection: {part}")


def read(path):
    check_path(path)
    if not path.is_file() or path.stat().st_size > 20000:
        raise ValueError(path)
    data = path.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != PIN:
        raise ValueError(f"Different content, preserved: {path}")
    return data


def main():
    data = read(Path(__file__).absolute().parent / NAME / "SKILL.md")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    root = home / "skills"
    target = root / NAME
    check_path(target)
    if target.exists():
        read(target / "SKILL.md")
        print("Verified existing router. No changes.")
        return
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root, prefix=".sgl-") as temp:
        stage = Path(temp) / NAME
        stage.mkdir()
        (stage / "SKILL.md").write_bytes(data)
        read(stage / "SKILL.md")
        check_path(target)
        if target.exists():
            raise FileExistsError(target)
        stage.rename(target)
    read(target / "SKILL.md")
    print("Installed SGL animation router with ten internal guides.")


if __name__ == "__main__":
    main()
