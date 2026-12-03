"""把網站做成預覽版（連結全部改成相對路徑），用來在 commit 前發佈到 claude.ai 私人預覽頁給 Plato 確認。
步驟：jekyll build --baseurl "" -d _preview_build ；python3 tools/make_preview.py ；發佈 _preview/index.html 與其他檔案。
"""
import os, re, shutil, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src, out = root / "_preview_build", root / "_preview"
shutil.rmtree(out, ignore_errors=True); shutil.copytree(src, out)
def rel(page_dir, target):
    path, _, frag = target.partition("#")
    if path.endswith("/") or path == "": path = path + "index.html"
    r = os.path.relpath(out / path.lstrip("/"), page_dir)
    return r + ("#" + frag if frag else "")
for f in out.rglob("*.html"):
    d = f.parent; s = f.read_text(encoding="utf-8")
    s = re.sub(r'(href|src)="(/(?!/)[^"]*)"', lambda m: f'{m.group(1)}="{rel(d, m.group(2))}"', s)
    s = re.sub(r"this\.src='(/[^']*)'", lambda m: f"this.src='{rel(d, m.group(1))}'", s)
    f.write_text(s, encoding="utf-8")
print("\n".join(str(p.relative_to(out)) for p in sorted(out.rglob("*")) if p.is_file()))
