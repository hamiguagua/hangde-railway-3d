"""Recompose a shot or the entire film from the original PNGs and the restored 01 project."""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from restore import ROOT, REPO, FRAMES, RestoreError, install, require


def span(shot):
    data = json.loads((ROOT / "frames.json").read_text("utf-8"))
    require(data["tag"] == FRAMES and data["repo"] == REPO, "帧清单与工程不匹配")
    rows = sorted(data["assets"], key=lambda i: i["shot"])
    require([r["shot"] for r in rows] == list(range(1, 18)), "镜头清单有误")
    first = 1
    for item in rows:
        require(item["first"] == first and first <= item["last"] <= 925, "不连续的帧号")
        first = item["last"] + 1
    require(first == 926, "镜头总长度有误")
    if shot is None:
        return 1, 925
    row = rows[shot-1]
    return row["first"], row["last"]


def main(argv=None):
    p = argparse.ArgumentParser(description="从 01 工程与原生 PNG 合成全片或单镜头，保留原有文件。")
    p.add_argument("--work", type=Path, default=ROOT / "work", help="与 restore.py 的 --dest 一致")
    p.add_argument("--frames-dir", type=Path, help="自选帧目录，保留 HD_0001.png 等原始帧号")
    p.add_argument("--width", type=int, default=1920, choices=[1280, 1920, 3840])
    p.add_argument("--shot", type=int, choices=range(1, 18), help="留空合成全部 925 帧")
    p.add_argument("--clean", action="store_true", help="不叠加片名及站点图文，保留声音")
    p.add_argument("--ffmpeg", help="ffmpeg.exe 的路径，默认读取 HD_FFMPEG 或 PATH")
    p.add_argument("--out", type=Path, help="输出 MP4 路径，不覆盖已有文件")
    p.add_argument("--check", action="store_true", help="仅检查帧是否齐全和 FFmpeg 路径")
    args = p.parse_args(argv)
    root = args.work.resolve()
    project = root / "杭德市域铁路_写实版37秒"
    tool = project / "05_渲染工具" / "encode.py"
    require(tool.is_file(), "没有找到正片工程。请先还原 scene，并检查 --work 所指目录。")
    a, z = span(args.shot)
    seq = (args.frames_dir or root / "HD30-Real" / "raw").resolve()
    for number in range(a, z + 1):
        file = seq / f"HD_{number:04}.png"
        require(file.is_file(), "找不到 " + str(file) + "，请按镜头还原 frames。")
    command = args.ffmpeg or os.environ.get("HD_FFMPEG")
    if command:
        ff = shutil.which(command)
        require(ff, "FFmpeg 路径无效")
    else:
        ff = None
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("hd_encode", tool)
    encoder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(encoder)
    ff = ff or encoder.find_ffmpeg()
    require(ff, "没有检测到 FFmpeg，请加 --ffmpeg 指定程序。")
    print(f"HD_{a:04} 至 HD_{z:04}　{z-a+1} 帧　{(z-a+1)/25:.2f} 秒　宽 {args.width} px")
    if args.check:
        print("帧序列文件齐全，找到 FFmpeg", ff)
        return
    name = f"shot{args.shot:02d}" if args.shot else "full"
    variant = "clean" if args.clean else "titles"
    default = project / "本机输出" / "原帧合成" / f"{name}-{args.width}-{variant}.mp4"
    dest = Path(os.path.abspath(args.out or default))
    require(dest.suffix.lower() == ".mp4" and not dest.exists() and not dest.is_symlink(),
            "请选择新的 .mp4 输出路径，已有文件不会覆盖。" + str(dest))
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent, prefix="hd-mix-") as d:
        temp = Path(d) / dest.name
        encoder.compose(seq, temp, labels=not args.clean, w=args.width, a=a, z=z, ff=ff, quiet=True)
        install(temp, dest)
    print("输出", dest)


if __name__ == "__main__":
    try:
        main()
    except (OSError, RestoreError, KeyError, ValueError, subprocess.CalledProcessError, AssertionError) as err:
        print("合成未完成。", err, file=sys.stderr)
        sys.exit(1)
