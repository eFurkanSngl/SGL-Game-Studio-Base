"""Run with Python 3.11 and Git. Does not run downloaded code."""
import os, shutil, subprocess, sys
from pathlib import Path

base = Path(__file__).resolve().parent
skills = Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")/"skills"
archive = Path.home()/"SGL-Resources"/"repos"
repos = [
  "Leonxlnx/taste-skill",
  "nexu-io/open-design",
  "anthropics/skills",
  "superdesigndev/superdesign",
  "DavidHDev/react-bits",
  "magicuidesign/magicui",
  "nateherkai/scroll-craft",
  "MengTo/threeui",
  "guillermolg00/morphicons",
  "megh-bari/pattern-craft",
  "kepano/flexoki",
  "rektdeckard/departure-mono",
  "microsoft/fluentui-emoji",
  "ParthJadhav/app-store-screenshots",
  "bernaferrari/FigmaToCode",
  "TripoGrowthLab/vibe-3d-router",
  "remi-kailli/blender-procedural-animation-skill",
  "Arminando/GameRig",
  "EatTheFuture/camera_shakify",
  "VAST-AI-Research/TripoSG",
  "Stability-AI/stable-fast-3d"
]
sources = [
  [
    "Leonxlnx/taste-skill",
    "skills/taste-skill"
  ],
  [
    "anthropics/skills",
    "skills/frontend-design"
  ],
  [
    "nateherkai/scroll-craft",
    "plugins/nateherk-design/skills/scroll-craft"
  ],
  [
    "ParthJadhav/app-store-screenshots",
    "skills/app-store-screenshots"
  ],
  [
    "bernaferrari/FigmaToCode",
    "apps/web/public/agents/figma-to-code"
  ],
  [
    "TripoGrowthLab/vibe-3d-router",
    "skills/vibe-3d-router"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/procedural-blender-animation"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-modeling"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-rigging"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-body-animation"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-hands-contacts"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-staging"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-mise-en-scene"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-lookdev"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-quality-review"
  ],
  [
    "remi-kailli/blender-procedural-animation-skill",
    "skills/three-d-finishing"
  ]
]
errors = []

def install(src):
    dest = skills/src.name
    if not (src/"SKILL.md").is_file():
        raise ValueError(f"Missing {src}")
    if dest.exists():
        if not (dest/"SKILL.md").is_file():
            raise ValueError(f"Check incomplete folder {dest}")
        print("Preserved", dest)
        return
    if any(f.is_symlink() for f in src.rglob("*")):
        raise ValueError(f"Review symbolic links in {src}")
    shutil.copytree(src, dest)
    print("Installed",dest)

def git(*args):
    return subprocess.check_output(["git", *map(str,args)],text=True).strip()

def main():
    skills.mkdir(parents=True,exist_ok=True)
    archive.mkdir(parents=True,exist_ok=True)
    for name in ["sgl-games-art","sgl-animation-studio"]:
        install(base/name)
    for repo in repos:
        folder = archive/repo
        url = "https://github.com/"+repo+".git"
        try:
            if not folder.exists():
                folder.parent.mkdir(parents=True,exist_ok=True)
                git("clone","--depth","1",url,folder)
            if not (folder/".git").is_dir() or git("-C",folder,"remote","get-url","origin") != url:
                raise ValueError(f"Check origin {folder}")
            print(repo,git("-C",folder,"rev-parse","HEAD"))
            for owner,path in sources:
                if owner == repo:
                    install(folder/path)
        except (OSError,ValueError,subprocess.CalledProcessError) as exc:
            errors.append(repo)
            print(exc,file=sys.stderr)
    if errors:
        sys.exit("Incomplete: "+", ".join(errors))
    print("Verified 21 checkouts and 18 skill folders. Restart Codex.")

if __name__ == "__main__":
    main()
