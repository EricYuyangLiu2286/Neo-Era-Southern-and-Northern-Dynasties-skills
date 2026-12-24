# -*- coding: utf-8 -*-
"""贴吧周更版（百度网盘）打包。

来源是已部署的 MOD 文件夹（只读）；只写 D:/BaiduNetdiskDownload 下新建的输出目录和 --record 记录文件。
用法见同目录 README.md「贴吧周更版」一节：

    python -I pack_tieba.py --version 0.3.7 --codename 黄浦江-v3 --record <记录.txt>
"""
import argparse
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone

V3 = r"D:\Users\Eric Liu\Documents\Paradox Interactive\Victoria 3"
SRC = os.path.join(V3, "nesnd-source")
MODNAME = "Neo-Era Southern and Northern Dynasties"
MOD = os.path.join(V3, "mod", MODNAME)
OUT_ROOT = r"D:\BaiduNetdiskDownload"
GUIDE = "NESND-本地安装说明.md"
VERSION_FILE = "nesnd_deploy_version.txt"
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tieba_install_guide.md")

lines = []


def log(s=""):
    print(s)
    lines.append(s)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tree(root):
    out = {}
    for r, _d, names in os.walk(root):
        for n in names:
            full = os.path.join(r, n)
            out[os.path.relpath(full, root).replace("\\", "/")] = full
    return out


def read(p):
    with open(p, encoding="utf-8-sig") as f:
        return f.read().strip()


def previous_release():
    """最近一次输出目录里的 zip 与它的版本号（从包名读；包名里没有就从包内 metadata 读）。打不开的 zip 跳过。"""
    dirs = sorted(d for d in glob.glob(os.path.join(OUT_ROOT, "NESND-release-*")) if os.path.isdir(d))
    for d in reversed(dirs):
        zips = glob.glob(os.path.join(d, "*.zip"))
        if len(zips) == 1 and zipfile.is_zipfile(zips[0]):
            m = re.search(r"贴吧周更版-(.+?)-Windows-", os.path.basename(zips[0]))
            if m:
                return zips[0], m.group(1)
            with zipfile.ZipFile(zips[0]) as z:
                meta = json.loads(z.read(f"{MODNAME}/.metadata/metadata.json").decode("utf-8-sig"))
            return zips[0], meta["version"]
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True, help="这一版的版本号，作者给；只写进包名和安装说明，不必等于 metadata.json 的 version")
    ap.add_argument("--codename", default="", help="版本代号，例如 黄浦江-v3")
    ap.add_argument("--stage", default="Beta", help="阶段字样，空字符串表示不写")
    ap.add_argument("--save-note", default=None, help="说明末尾的存档一句；默认按上一版版本号生成")
    ap.add_argument("--record", required=True, help="记录文件路径")
    a = ap.parse_args()
    ok = True

    def check(cond, msg):
        nonlocal ok
        log(("PASS " if cond else "FAIL ") + msg)
        ok = ok and cond
        return cond

    # 1. 来源核对：三个版本号一致；MOD 文件夹每个文件与源目录同名文件相同
    log("== 来源核对")
    with open(os.path.join(SRC, "update_record.json"), encoding="utf-8-sig") as f:
        rec = json.load(f)
    last = rec[-1] if isinstance(rec, list) else rec["records"][-1]
    last_v = last.get("version") or last.get("deploy_version")
    v_mod, v_src = read(os.path.join(MOD, VERSION_FILE)), read(os.path.join(SRC, VERSION_FILE))
    if not check(v_mod == v_src == last_v, f"部署版本号 MOD={v_mod} 源={v_src} 记录={last_v}"):
        raise SystemExit("版本号不一致：按 AGENTS.md 开工前检查第 3 条停下，交作者")
    mod_files = tree(MOD)
    mod_sha = {k: sha(v) for k, v in mod_files.items()}
    differ = [k for k in mod_sha if k != VERSION_FILE
              and (not os.path.isfile(os.path.join(SRC, k)) or sha(os.path.join(SRC, k)) != mod_sha[k])]
    check(not differ, f"MOD 文件夹 {len(mod_sha)} 个文件与源目录同名文件相同；不同：{differ[:20]}")
    dirty = subprocess.run(["git", "-C", SRC, "status", "--porcelain"], capture_output=True, text=True,
                           encoding="utf-8").stdout.splitlines()
    dirty_in_mod = [l for l in dirty if l[3:].strip('"') in mod_sha]
    head = subprocess.run(["git", "-C", SRC, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    check(not dirty_in_mod, f"包内文件都已提交（HEAD {head}）；未提交而在包内：{dirty_in_mod}")
    with open(os.path.join(MOD, ".metadata", "metadata.json"), encoding="utf-8-sig") as f:
        meta = json.load(f)
    game = meta["supported_game_version"]
    # 包的版本号由作者给，与 metadata.json 的 version 无关，两者可以不同（作者 2026-12-24：本地版本号不动）。
    log(f"包的版本号 {a.version}；metadata.json version {meta['version']}（不改）；适配 {game}")
    if not ok:
        raise SystemExit("来源核对未过，停下")

    # 2. 复制
    now = datetime.now(timezone.utc)
    out = os.path.join(OUT_ROOT, "NESND-release-" + now.strftime("%Y%m%dT%H%M%SZ"))
    if os.path.exists(out):
        raise SystemExit(f"输出目录已存在：{out}")
    prev_zip, prev_ver = previous_release()
    day = datetime.now().strftime("%Y.%m.%d")
    zp = os.path.join(out, f"万众之朝贴吧周更版-{a.version}-Windows-{day}.zip")
    mod = os.path.join(out, MODNAME)
    log("")
    log(f"输出目录：{out}")
    shutil.copytree(MOD, mod, ignore=lambda d, names: [VERSION_FILE] if os.path.samefile(d, MOD) else [])

    # 3. 安装说明
    label = a.version + (f"「{a.codename}」" if a.codename else "") + (f" {a.stage}" if a.stage else "")
    vline = f"MOD 版本 **{label}**，贴吧周更版 **{day}**，适配《Victoria 3》**{game}**。"
    note = a.save_note if a.save_note is not None else (
        f"{prev_ver} 的存档不能继续游玩本版，请新开一局。" if prev_ver else "")
    with open(TEMPLATE, encoding="utf-8") as f:
        g = f.read()
    g = g.replace("{VERSION_LINE}", vline).replace("{SAVE_NOTE}", note).rstrip("\n") + "\n"
    with open(os.path.join(out, GUIDE), "w", encoding="utf-8", newline="\n") as f:
        f.write(g)
    log(f"说明第 3 行：{vline}")
    log(f"说明末句：{note}")

    # 4. 打包：说明在前，再按路径排序放 MOD 文件夹；无目录条目
    files = tree(mod)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(os.path.join(out, GUIDE), GUIDE)
        for rel in sorted(files):
            z.write(files[rel], f"{MODNAME}/{rel}")

    # 5. 验证
    log("")
    log("== 验证")
    after = {k: sha(v) for k, v in tree(MOD).items()}
    check(after == mod_sha, "MOD 文件夹打包前后不变")
    out_sha = {k: sha(v) for k, v in files.items()}
    expect = {k: v for k, v in mod_sha.items() if k != VERSION_FILE}
    check(out_sha == expect, f"输出 MOD 文件夹 {len(out_sha)} 个文件 = MOD 文件夹去掉 {VERSION_FILE}")
    with zipfile.ZipFile(zp) as z:
        infos = z.infolist()
        names = [i.filename for i in infos]
        check(len(infos) == len(out_sha) + 1 and names[0] == GUIDE, f"zip {len(infos)} 条，第一条是说明")
        check(sorted({n.split('/')[0] for n in names}) == sorted([GUIDE, MODNAME]), "zip 根目录只有说明与 MOD 文件夹")
        check(not any(i.is_dir() for i in infos), "无目录条目")
        check(all(i.compress_type == zipfile.ZIP_DEFLATED for i in infos), "全部 DEFLATED")
        check(all(i.flag_bits & 0x800 for i in infos if any(ord(c) > 127 for c in i.filename)),
              "非 ASCII 文件名都带 UTF-8 标记（本机控制台显示乱码是 GBK 显示问题）")
        mism = [i.filename for i in infos
                if hashlib.sha256(z.read(i)).hexdigest() != sha(os.path.join(out, *i.filename.split("/")))]
        check(not mism, f"每条 SHA-256 与输出目录一致；不一致：{mism}")
        zm = json.loads(z.read(f"{MODNAME}/.metadata/metadata.json").decode("utf-8-sig"))
        check(zm["version"] == meta["version"] and zm["supported_game_version"] == game,
              f"包内 metadata 与 MOD 文件夹相同：{zm['version']} / {zm['supported_game_version']}")
        new_map = {i.filename: i.file_size for i in infos}
        new_crc = {i.filename: i.CRC for i in infos}
    size = os.path.getsize(zp)
    log(f"zip：{zp}，{size:,} 字节（{size / 2**20:.1f} MiB）")

    if prev_zip:
        with zipfile.ZipFile(prev_zip) as z:
            old_map = {i.filename: i.file_size for i in z.infolist()}
            old_crc = {i.filename: i.CRC for i in z.infolist()}
        added = sorted(set(new_map) - set(old_map))
        removed = sorted(set(old_map) - set(new_map))
        changed = sorted(n for n in new_map if n in old_map and n != GUIDE and new_crc[n] != old_crc[n])
        log("")
        log(f"== 与上一版 {prev_ver}（{prev_zip}）对比")
        log(f"上一版 {len(old_map)} 条、{os.path.getsize(prev_zip):,} 字节；本版 {len(new_map)} 条、{size:,} 字节")
        log(f"新增 {len(added)} 个，删去 {len(removed)} 个，内容改动 {len(changed)} 个（按 CRC，不含说明）")
        for n in added:
            log(f"    + {n}")
        for n in removed:
            log(f"    - {n}")
        for n in changed:
            log(f"    * {n}")

    log("")
    log("结论：" + ("PASS" if ok else "FAIL"))
    os.makedirs(os.path.dirname(os.path.abspath(a.record)), exist_ok=True)
    with open(a.record, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
