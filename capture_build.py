"""Run from the clean OpenWrt checkout after make, with one target output path."""
import hashlib
from pathlib import Path
import subprocess
import sys
import zipfile

def revision(tree):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(tree), *args], text=True).strip()
    if git("status", "--porcelain", "--untracked-files=no"):
        raise ValueError(f"Uncommitted tracked changes in {tree}")
    return git("rev-parse", "HEAD")

def capture(target):
    feeds = sorted(p for p in Path("feeds").iterdir() if p.is_dir() and not p.is_symlink())
    if not feeds:
        raise ValueError("Missing feeds")
    pins = [f"{p.name} {revision(p)}" for p in feeds]
    files = [Path(".config"), Path("COPYING"), Path("feeds.conf" if Path("feeds.conf").is_file() else "feeds.conf.default")]
    for pattern in ("config.buildinfo", "feeds.buildinfo", "version.buildinfo", "*.manifest", "*.bin"):
        found = sorted(target.glob(pattern))
        if not found:
            raise ValueError(pattern)
        files.extend(found)
    metadata = "OpenWrt " + revision(Path(".")) + "\n" + "\n".join(pins) + "\n"
    sums = "".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n" for p in files)
    patch = Path(__file__).parent / "patches/cudy-p2-openwrt-25.12.5.patch"
    with zipfile.ZipFile("build-record.zip", "x", zipfile.ZIP_DEFLATED) as out:
        out.writestr("revisions.txt", metadata)
        out.writestr("SHA256SUMS", sums)
        out.write(patch, patch.name)
        for p in files:
            if p.suffix != ".bin":
                out.write(p, p.name)

if __name__ == "__main__":
    capture(Path(sys.argv[1]))
