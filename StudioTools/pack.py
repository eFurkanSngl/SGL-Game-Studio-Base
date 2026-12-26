"""Pinned SGL pack. No upstream scripts, package managers or model downloads."""
import argparse, hashlib, json, os, re, shutil, stat, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).absolute().parent
HOME = Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")
PINS = {
  "Leonxlnx/taste-skill": "bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb",
  "nexu-io/open-design": "d135716440d37817a35256debba056e291543eff",
  "anthropics/skills": "719bc4d770751e89b8937629f83a2f87bcdef070",
  "superdesigndev/superdesign": "49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19",
  "DavidHDev/react-bits": "fe3cfe81771372a90ca7803d36b487f7c51a0abf",
  "magicuidesign/magicui": "d14087cfba7c74ad9ac8d2bc5a4f161292269578",
  "nateherkai/scroll-craft": "75d81f74e83692add18cd7a8a8e078b8a887a579",
  "MengTo/threeui": "68802d5428071ada5c20db8094b1649e6bb770ed",
  "guillermolg00/morphicons": "8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df",
  "megh-bari/pattern-craft": "1550af7903f50b4f19a1b44786f27ca01f3ef6ab",
  "kepano/flexoki": "8d723bac4a9ac46adfdf99d42155286977aac72a",
  "rektdeckard/departure-mono": "75152a3f1e6dacdd248a6c397c97dbf27e33eea0",
  "microsoft/fluentui-emoji": "1ffb34c752ecf5d402f04cfb4b392c77f57c54bc",
  "ParthJadhav/app-store-screenshots": "4214aa67f1648c58da137b09f69288c23d97fe18",
  "bernaferrari/FigmaToCode": "d279a7149cc305da2b8fad8072b7a230068a0395",
  "TripoGrowthLab/vibe-3d-router": "ce982d523c6a48bbfbbd5e5319e38c4d59cdb3f8",
  "remi-kailli/blender-procedural-animation-skill": "16b6356e1cfce6bfeaebd9803567fe7d3910c2fa",
  "Arminando/GameRig": "f5529583aae75c304f70cc258a341fa1e51cea6b",
  "EatTheFuture/camera_shakify": "a59d9f91dd899dd5e8539dec1e7d5d2c69516920",
  "VAST-AI-Research/TripoSG": "a2fce33522cebc080247ad35ab811aeeedc19581",
  "Stability-AI/stable-fast-3d": "ff21fc491b4dc5314bf6734c7c0dabd86b5f5bb2"
}
SOURCES = [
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
LOCAL = {"sgl-animation-studio":"4d83b6e633d495570e97acfd4195dc9b97e09cc249375fc2b1f042d666be441d",
         "sgl-web-app":"65441473c65243fbc542fd8b42802844a7495e409042f93d5156019a7763c5f8"}
RIVE = "https://github.com/rive-app/rive-unity.git?path=package#b2c19c636d5b98af539dcf7abb94c83f280633d4"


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



def safe(p):
    check_path(p)
    return p

def digest(p):
    return hashlib.sha256(safe(p).read_bytes().replace(b"\r\n",b"\n")).hexdigest()

def acquire(repo):
    sha = PINS[repo]
    folder = safe(HOME/"sgl-sources"/repo/sha)
    folder.parent.mkdir(parents=True, exist_ok=True)
    if folder.exists():
        if not safe(folder/".git").is_dir():
            fail("Unknown archive: "+repo)
        return folder
    with tempfile.TemporaryDirectory(dir=folder.parent) as temp:
        work = Path(temp)/"repo"
        env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
        def git(*args):
            return subprocess.check_output(["git","-c","core.hooksPath="+str(Path(temp)/"no-hooks"),
                "-c","core.symlinks=false",*args],cwd=temp,env=env,text=True).strip()
        git("init","-q",str(work))
        git("-C",str(work),"fetch","--no-tags","--depth=1","https://github.com/"+repo+".git",sha)
        if git("-C",str(work),"rev-parse","FETCH_HEAD") != sha:
            raise ValueError(repo)
        listing = git("-C",str(work),"ls-tree","-r",sha)
        for owner,rel in SOURCES:
            if owner == repo and any(line.startswith(("120000","160000")) and "\t"+rel+"/" in line for line in listing.splitlines()):
                raise ValueError("Linked skill "+rel)
        git("-C",str(work),"checkout","-q","--detach",sha)
        work.rename(folder)
    return folder

def tree(p):
    result = {}
    for root, dirs, names in os.walk(safe(p),onerror=lambda e: fail(str(e))):
        for name in dirs+names:
            child = safe(Path(root)/name)
            if name in names:
                if not child.is_file():
                    fail(str(child))
                result[child.relative_to(p).as_posix()] = digest(child)
    if "SKILL.md" not in result:
        fail(str(p))
    return result

def fail(message):
    raise ValueError(message)

def publish(src, name, local=False):
    target = safe(HOME/"skills"/name)
    target.parent.mkdir(parents=True, exist_ok=True)
    expected = {"SKILL.md":LOCAL[name]} if local else tree(src)
    if target.exists():
        if tree(target) != expected:
            fail("Existing skill preserved: "+name)
        print("Verified",name)
        return
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp)/name
        if local:
            stage.mkdir()
            shutil.copyfile(safe(src/"SKILL.md"),stage/"SKILL.md")
        else:
            shutil.copytree(src,stage,symlinks=True)
        if tree(stage) != expected or safe(target).exists():
            fail(name)
        stage.rename(target)
    print("Installed",name)

def rive(project):
    p = safe(Path(project).absolute())
    settings = safe(p/"ProjectSettings"/"ProjectSettings.asset").read_text(encoding="utf-8-sig")
    title = re.search(r'(?im)^\s*productName:[ \t]*["\x27]?([^"\x27\r\n]+)',settings)
    name = title.group(1).strip().casefold() if title else ""
    alias = name == "tilematch" and p.name.casefold() == "tile clubs 2"
    if not safe(p/"Assets").is_dir() or not (alias or re.fullmatch(r"tile[ _-]*clubs",name)):
        fail("Expected Tile Clubs Unity project")
    if (p/"Temp"/"UnityLockfile").exists():
        fail("Close Unity before editing the project manifest")
    version = safe(p/"ProjectSettings"/"ProjectVersion.txt").read_text()
    v = re.search(r"m_EditorVersion: (\d+)\.(\d+)",version)
    if not v or tuple(map(int,v.groups())) < (2022,3):
        fail("Review Shader Graph 14 compatibility")
    path = safe(p/"Packages"/"manifest.json")
    raw = path.read_bytes()
    doc = json.loads(raw.decode("utf-8-sig"))
    deps = doc["dependencies"]
    key = "app.rive.rive-unity"
    if key in deps:
        if deps[key] != RIVE:
            fail("Existing Rive preserved")
        print("Rive already declared")
        return
    for k in ("com.unity.shadergraph","com.unity.render-pipelines.universal","com.unity.render-pipelines.high-definition"):
        if k in deps and not re.match(r"^14\.",deps[k]):
            fail("Review render pipeline before adding Rive")
    deps[key] = RIVE
    backup = safe(p/"Packages"/("manifest.pre-sgl-"+hashlib.sha256(raw).hexdigest()[:12]+".bak"))
    if not backup.exists():
        with backup.open("xb") as out:
            out.write(raw)
    if backup.read_bytes()!=raw:
        fail("Backup mismatch")
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        new = Path(tmp)/"manifest.json"
        new.write_text(json.dumps(doc,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        if path.read_bytes()!=raw:
            fail("Manifest changed")
        os.replace(new,path)
    print("Tile Clubs Rive declared. Unity resolution and play test pending.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pack",choices=["all","animation","games","web","local"],default="local")
    parser.add_argument("--tile-clubs")
    args = parser.parse_args()
    errors=[]
    def attempt(func,*params):
        try:
            func(*params)
        except (OSError,ValueError,KeyError,subprocess.CalledProcessError) as e:
            errors.append(str(e))
    if args.tile_clubs:
        attempt(rive,args.tile_clubs)
    for name in LOCAL:
        if args.pack in ("all","local","animation" if name=="sgl-animation-studio" else "web"):
            attempt(publish,ROOT/name,name,True)
    wanted={"local":[], "all":range(16),"web":[0,1,2,3,4],"animation":range(6,16),"games":[0,3,5,6,7,8]}[args.pack]
    def install(repo):
        folder = acquire(repo)
        
        def git(*args):
            return subprocess.check_output(["git","--no-optional-locks","-C",str(folder),"-c","core.fsmonitor=false",*args],text=True).strip()
        if git("rev-parse","HEAD")!=PINS[repo] or git("status","--porcelain","--ignored","--untracked-files=all"):
            fail("Changed checkout preserved: "+repo)
        for i in wanted:
            owner,rel=SOURCES[i]
            if repo==owner:
                attempt(publish,folder/rel,rel.split("/")[-1])
    for repo in PINS:
        if args.pack=="all" or any(SOURCES[i][0]==repo for i in wanted):
            attempt(install,repo)
    if errors:
        raise SystemExit("\n".join(errors))

if __name__=="__main__":
    main()
