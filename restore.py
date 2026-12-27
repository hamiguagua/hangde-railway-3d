"""Restore the HangDe release using Python 3.9+ stdlib. Downloading is opt-in."""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
from http.client import IncompleteRead
from urllib.error import HTTPError, URLError
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
import zipfile

ROOT = Path(__file__).resolve().parent
REPO = "hamiguagua/hangde-railway-3d"
TAG = "v1.0.0"
FRAMES = TAG + "-frames"
CHUNK = 4 * 1024 * 1024
PRESETS = {
    "watch": ("filmhd",),
    "movie": ("film4k",),
    "scene": ("project",),
    "project": ("project", "filmhd", "film4k", "clean"),
    "covers": ("covers",),
    "reference": ("reference",),
    "master": ("edit", "prores"),
    "source": ("source",),
    "frames": tuple(f"shot{i:02d}" for i in range(1, 18)),
    "clean": ("clean",),
    "all": ("project", "filmhd", "film4k", "clean", "covers", "reference",
            "edit", "prores", "source"),
}


class RestoreError(Exception):
    pass


def require(test, why):
    if not test:
        raise RestoreError(why)


def safe(root, name):
    """Treat every archive member as untrusted, even on Windows."""
    parts = name.split("/")
    require("\\" not in name and ":" not in name and "\x00" not in name
            and all(x not in {"", ".", ".."} and not x.endswith((" ", "."))
                    and not re.fullmatch(r"(?i)(?:aux|con|prn|nul|com\d|lpt\d)(\..*)?", x)
                    for x in parts), "发现不安全的文件路径")
    p = root.joinpath(*parts)
    cur = root
    for segment in parts:
        cur = cur / segment
        require(not cur.is_symlink() and not getattr(cur, "is_junction", lambda: False)(),
                "拒绝通过软链接写入 " + str(cur))
    require(root in p.resolve().parents, "路径超出所选目录")
    return p


def checksum(path):
    h = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def correct(path, row):
    return (path.is_file() and path.stat().st_size == row["bytes"]
            and checksum(path) == row["sha256"])


def verify(path, row):
    require(correct(path, row), "缺少文件或校验未通过，原文件已保留。请检查 " + str(path))


def install(tmp, dest):
    """Create a destination only if it doesn't exist. Temp and destination share a volume."""
    try:
        os.link(tmp, dest)
    except FileExistsError:
        raise RestoreError("目标已存在，拒绝覆盖 " + str(dest))
    except OSError:
        with dest.open("xb") as out, tmp.open("rb") as inp:
            shutil.copyfileobj(inp, out, CHUNK)


def fetch_public(row, incoming, tag):
    """Retry transient errors. Keep partial bytes only in this task's temporary directory."""
    require(tag in (TAG, FRAMES), "未知的发行版本")
    name = row["name"]
    require(re.fullmatch(r"\d\d-HangDe-[A-Za-z0-9.\-]+", name), "附件名无效")
    expected = row["bytes"]
    require(isinstance(expected, int) and expected > 0, "附件尺寸无效")
    url = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
    require(not incoming.exists(), "下载临时文件已存在")
    for attempt in range(3):
        start = incoming.stat().st_size if incoming.exists() else 0
        if start == expected:
            return  # get_assets() always verifies the SHA-256 before installation.
        headers = {"User-Agent": "HangDe-Restore/1.0", "Accept-Encoding": "identity"}
        if start:
            headers["Range"] = f"bytes={start}-"
        if attempt:
            print(f"  {name}  网络中断，正在重试 {attempt}/2", flush=True)
        request = Request(url, headers=headers)
        try:
            with urlopen(request, timeout=120) as response:
                origin = urlsplit(response.geturl())
                host = origin.hostname or ""
                require(origin.scheme == "https" and (host == "github.com" or host.endswith(".githubusercontent.com")),
                        "下载跳转到了非 GitHub 地址")
                status = getattr(response, "status", 200)
                if status == 206:
                    content_range = response.headers.get("Content-Range", "")
                    require(content_range == f"bytes {start}-{expected-1}/{expected}",
                            "服务器返回的分段范围不匹配")
                else:
                    require(status == 200, "服务器状态异常")
                    start = 0  # Server ignored Range. Restart inside the temporary directory.
                total, shown = start, start * 100 // expected
                with incoming.open("ab" if start else "wb") as output:
                    for block in iter(lambda: response.read(CHUNK), b""):
                        total += len(block)
                        require(total <= expected, "服务器返回的附件尺寸异常")
                        output.write(block)
                        pct = total * 100 // expected
                        if pct >= shown + 10:
                            print(f"  {name}  {pct}%", flush=True)
                            shown = pct
                if total == expected:
                    return
        except HTTPError as exc:
            exc.close()
            if exc.code not in (408, 500, 502, 503, 504):
                raise RestoreError(f"GitHub 返回 HTTP {exc.code}，请检查 {name} 的下载页面") from None
        except (URLError, TimeoutError, ConnectionError, IncompleteRead):
            pass
    raise RestoreError("下载中断，请重新执行命令补齐 " + name)


def get_assets(rows, cache, download, gh, tag):
    cache.mkdir(parents=True, exist_ok=True)
    for i, row in enumerate(rows, 1):
        name = row["name"]
        dest = safe(cache, name)
        require(re.fullmatch(r"\d\d-HangDe-[A-Za-z0-9.\-]+", name), "附件名无效")
        print(f"[{i:02d}/{len(rows):02d}] {name}  {row['bytes']/1048576:.1f} MiB", flush=True)
        if not dest.exists() and download:
            require(shutil.disk_usage(cache).free >= row["bytes"], "下载目录剩余空间不足")
            with TemporaryDirectory(prefix="hd-", dir=cache) as td:
                incoming = safe(Path(td), name)
                if gh:
                    require(shutil.which(gh), "请检查 --gh 路径，或用默认的匿名下载方式。")
                    subprocess.run([gh, "release", "download", tag, "--repo", REPO,
                                    "--pattern", name, "--dir", td], check=True)
                else:
                    fetch_public(row, incoming, tag)
                verify(incoming, row)
                install(incoming, dest)
        verify(dest, row)


def write_file(incoming, row, dest):
    if dest.exists():
        verify(dest, row)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="hd-", dir=dest.parent) as td:
        temp = Path(td) / "item"
        h = hashlib.sha256()
        total = 0
        with temp.open("xb") as out:
            for file in incoming:
                for block in iter(lambda: file.read(CHUNK), b""):
                    total += len(block)
                    require(total <= row["bytes"], "超过原文件长度 " + dest.name)
                    h.update(block)
                    out.write(block)
        require(total == row["bytes"] and h.hexdigest() == row["sha256"], "文件内容不匹配 " + dest.name)
        install(temp, dest)


def parts(paths):
    for path in paths:
        with path.open("rb") as f:
            yield f


def restore(rows, files, cache, target):
    # Check existing files before writing anything. Users can always select a fresh destination.
    todo = 0
    for name, row in files.items():
        p = safe(target, name)
        if p.exists():
            verify(p, row)
        else:
            todo += row["bytes"]
    target.mkdir(parents=True, exist_ok=True)
    require(shutil.disk_usage(target).free >= todo, "还原目录空间不足")
    combined = defaultdict(list)
    seen = set()
    for r in rows:
        path = safe(cache, r["name"])
        if r["kind"] == "part":
            combined[r["target"]].append((r["part"], path))
            continue
        print("还原", path.name, flush=True)
        if r["kind"] == "file":
            name = r["target"]
            require(name in files and name not in seen, "清单或文件重复 " + name)
            write_file(parts([path]), files[name], safe(target, name))
            seen.add(name)
        else:
            require(r["kind"] == "zip", "未知文件类型")
            with zipfile.ZipFile(path) as arc:
                for member in arc.infolist():
                    if member.is_dir():
                        continue
                    name = member.filename
                    dest = safe(target, name)
                    require(not stat.S_ISLNK(member.external_attr >> 16), "拒绝解压链接 " + name)
                    require(name in files and name not in seen and files[name]["group"] == r["group"]
                            and files[name]["bytes"] == member.file_size, "检查压缩包内的文件 " + name)
                    with arc.open(member) as f:
                        write_file([f], files[name], dest)
                    seen.add(name)
    for name, seq in combined.items():
        seq.sort()
        require([n for n, _ in seq] == list(range(1, len(seq)+1)) and name in files and name not in seen,
                "缺少分卷，或分卷次序错误 " + name)
        print("按原始字节合并", name, flush=True)
        write_file(parts(p for _, p in seq), files[name], safe(target, name))
        seen.add(name)
    require(seen == files.keys(), "恢复清单不完整")


def interactive():
    options = {
        "1": ("project", "完整 37 秒工程、4K 视频与 1080p"),
        "2": ("scene", "只要三维场景、分轨与轻量预览"),
        "3": ("covers", "横竖封面和 PSD"),
        "4": ("reference", "实景出处和作者索引（仅原站链接）"),
        "5": ("master", "后期母版、字幕和分轨"),
        "6": ("source", "建模脚本与输入素材"),
        "7": ("clean", "只要 4K 无叠加字幕视频"),
        "8": ("all", "主发行版全部文件（不含原始 PNG）"),
        "9": ("watch", "只看 1080p 成片"),
        "0": ("movie", "只要 4K 成片"),
        "F": ("frames", "原始 4K PNG 帧，可下载单个镜头或全部 17 镜"),
    }
    print("杭德市域铁路  /  开源版下载和还原\n")
    for number, (_, label) in options.items():
        print("  " + number + "   " + label)
    key = input("\n输入编号后按回车，直接回车退出。 ").strip().upper()
    if not key:
        return
    require(key in options, "请输入有效编号")
    selection = [options[key][0]]
    if key == "F":
        shot = input("镜头号 1 至 17，直接回车选择全部 925 帧。 ").strip()
        if shot:
            require(shot.isdecimal() and 1 <= int(shot) <= 17, "请输入 1 至 17 之间的镜头号")
            selection += ["--shot", shot]
    main(selection + ["--list"])
    print("\n附件目录", ROOT / "downloads")
    print("还原目录", ROOT / "work")
    print("\n1   从 GitHub 公开发行版自动下载并还原")
    print("2   离线还原已放入 downloads 的附件")
    print("3   仅检查已还原内容")
    key = input("选择操作，直接回车退出。 ").strip()
    if not key:
        return
    require(key in {"1", "2", "3"}, "请输入有效操作")
    main(selection + {"1": ["--download"], "2": [], "3": ["--verify"]}[key])


def main(argv=None):
    parser = argparse.ArgumentParser(description="杭德市域铁路开源版 · 附件校验与工程还原")
    parser.add_argument("preset", choices=PRESETS, nargs="?", default="project")
    parser.add_argument("--shot", type=int, choices=range(1, 18), help="只在 frames 模式下选择一个镜头")
    parser.add_argument("--cache", type=Path, default=ROOT / "downloads", help="附件存放位置")
    parser.add_argument("--dest", type=Path, default=ROOT / "work", help="还原目录")
    parser.add_argument("--gh", default=None, help="可选，指定 GitHub CLI 的路径。默认匿名下载")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="只列出附件和空间用量")
    mode.add_argument("--download", action="store_true", help="从公开 Release 获取缺少的附件，再校验并还原")
    mode.add_argument("--verify", action="store_true", help="只检查已还原的文件，无需附件")
    mode.add_argument("--check-cache", action="store_true", help="只检查本地附件")
    a = parser.parse_args(argv)
    cache, dest = a.cache.resolve(), a.dest.resolve()
    require(cache != dest, "附件目录和还原目录必须分开")
    is_frames = a.preset == "frames"
    require(a.shot is None or is_frames, "--shot 只适用于 frames 模式")
    tag, manifest = (FRAMES, "frames.json") if is_frames else (TAG, "manifest.json")
    doc = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
    require(doc["version"] == 1 and doc["tag"] == tag and doc["repo"] == REPO, "清单与工程版本不匹配")
    groups = {f"shot{a.shot:02d}"} if a.shot else set(PRESETS[a.preset])
    selected = [r for r in doc["assets"] if r["group"] in groups]
    files = [r for r in doc["files"] if r["group"] in groups]
    require({i["group"] for i in selected} == groups and {i["group"] for i in files} == groups, "清单缺少附件或文件")
    require(len(files) == len({i["path"].casefold() for i in files}), "清单存在重名文件")
    expected = {r["path"]: r for r in files}
    size = sum(r["bytes"] for r in selected)
    needed = sum(r["bytes"] for r in files)
    print(f"{a.preset} · 附件 {len(selected)} 个，{size/1e9:.2f} GB · 还原 {len(files)} 个文件，{needed/1e9:.2f} GB")
    if a.list:
        for r in selected:
            print(f"{r['name']:32s} {r['bytes']/1048576:7.1f} MiB   {r['title']}")
        return
    if not a.verify:
        get_assets(selected, cache, a.download, a.gh, tag)
        if a.check_cache:
            print("所有选定附件 SHA-256 校验通过")
            return
        restore(selected, expected, cache, dest)
    print("正在逐文件核对 SHA-256 …", flush=True)
    for name, row in expected.items():
        verify(safe(dest, name), row)
    print(f"校验通过，共 {len(files)} 个文件。\n{dest}")


if __name__ == "__main__":
    try:
        if len(sys.argv) == 2 and sys.argv[1] == "--menu":
            interactive()
        else:
            main()
    except (EOFError, OSError, RestoreError, ValueError, KeyError, subprocess.CalledProcessError,
            zipfile.BadZipFile) as exc:
        print("已停止。", exc, file=sys.stderr)
        sys.exit(1)
