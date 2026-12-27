"""Build one experimental Blender file from package 09, keeping the delivered scenes intact."""
from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import mkdtemp

from restore import ROOT, RestoreError, require

IDS = ("lake", "platform", "interior", "head", "eyes", "running", "hero",
       "viaduct", "windshield", "tiaoxi", "wetland", "city", "station",
       "campus", "arrival", "open", "plaza")


def main():
    p = argparse.ArgumentParser(description="从 09 包生成单独的场景副本，不渲染，不写回交付的 .blend。")
    p.add_argument("number", type=int, choices=range(1, 18), nargs="?")
    p.add_argument("--list", action="store_true", help="显示镜头编号与脚本参数")
    p.add_argument("--work", type=Path, default=ROOT / "work", help="与 restore.py 的 --dest 一致")
    p.add_argument("--blender", default=os.environ.get("HD_BLENDER", "blender"), help="Blender 4.5 可执行程序")
    a = p.parse_args()
    table = ROOT / "guide/project/04_说明与参考/17镜头_三维场景核对.csv"
    with table.open(encoding="utf-8-sig", newline="") as f:
        data = list(csv.DictReader(f))
    require([int(x["序号"]) for x in data] == list(range(1, 18)), "三维场景核对表有误")
    if a.list or a.number is None:
        for key, row in zip(IDS, data):
            print(f'{int(row["序号"]):02}   {key:11} {row["源场景"]}')
        return
    idx = a.number - 1
    src = a.work.resolve() / "HD30-Real"
    program = src / "src/main.py"
    require(program.is_file() and (src / "tex").is_dir(), "先执行 python restore.py source，或检查 --work。")
    blender = shutil.which(a.blender)
    require(blender, "请用 --blender 指定 Blender 4.5，或配置 HD_BLENDER。")
    versions = src / "versions"
    versions.mkdir(exist_ok=True)
    trial = Path(mkdtemp(prefix=f"shot{a.number:02d}-", dir=versions))
    params = [f"shot={IDS[idx]}", "native=3840", "spp=" + data[idx]["采样上限"],
              "save", "candidate=" + trial.name, "noshow"]
    if IDS[idx] == "hero":
        params.append("nose=loft")
    print("试验目录", trial, flush=True)
    subprocess.run([blender, "-b", "--factory-startup", "--disable-autoexec",
                    "--python-exit-code", "1", "--python", str(program), "--", *params],
                   cwd=src.parent, check=True)
    dest = trial / data[idx]["源场景"]
    require(dest.is_file() and dest.stat().st_size > 0, "没有找到生成的场景")
    print("已生成独立副本", dest)


if __name__ == "__main__":
    try:
        main()
    except (OSError, RestoreError, KeyError, ValueError, subprocess.CalledProcessError) as err:
        print("场景生成未完成。", err, file=sys.stderr)
        sys.exit(1)
