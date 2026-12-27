"""Blender 4.5 LTS. Check local assets and camera bindings without saving any file."""
from pathlib import Path
import argparse
import json
import sys

import bpy


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def audit(root, file, kind):
    bpy.ops.wm.open_mainfile(filepath=str(file), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    settings = scene.render

    def external(path):
        absolute = Path(bpy.path.abspath(path)).resolve()
        ensure(path.startswith("//") and absolute.is_relative_to(root) and absolute.is_file(),
               f"请检查相对路径 {path}")

    for lib in bpy.data.libraries:
        external(lib.filepath)
    images = [i for i in bpy.data.images if i.users and i.source in ("FILE", "MOVIE", "SEQUENCE")]
    for image in images:
        ensure(image.packed_file, "图像未打包 " + image.name)
    for font in bpy.data.fonts:
        if font.users and font.filepath not in ("", "<builtin>"):
            ensure(font.packed_file, "外部字体 " + font.name)
    strips = list(scene.sequence_editor.strips) if scene.sequence_editor else []
    if kind in ("scene", "cover"):
        ensure(scene.camera and scene.camera.name in scene.objects and settings.engine == "CYCLES",
               "检查相机与 Cycles 设置")
        ensure(sorted([settings.resolution_x, settings.resolution_y]) == [2160, 3840], "检查分辨率")
        if file.name.startswith("14_"):
            ensure(any(o.type == "CAMERA" and o.name.startswith("备用") for o in scene.objects),
                   "缺少校园备用机位")
        if kind == "scene":
            ensure((scene.frame_start, scene.frame_end) == FRANGES[file.name], "镜头帧数不匹配")
    else:
        ensure(settings.fps == 25 and settings.fps_base == 1 and scene.frame_start == 1
               and scene.frame_end == 925, "检查剪辑帧率与时长")
        ensure(len(strips) == (35 if kind == "master" else 40), "条带数量不匹配")
        for strip in strips:
            if strip.type == "MOVIE":
                external(strip.filepath)
                ensure(strip.frame_duration >= strip.frame_final_duration, "视频过短 " + strip.name)
            elif strip.type == "SOUND":
                external(strip.sound.filepath)
            elif strip.type == "IMAGE":
                for element in strip.elements:
                    external(strip.directory.rstrip("/") + "/" + element.filename)
            elif strip.type == "SCENE":
                ensure(strip.scene.camera and strip.scene.render.engine == "CYCLES", "场景条异常")
        if kind == "assembly":
            ensure(len(bpy.data.libraries) == 17 and sum(i.type == "SCENE" for i in strips) == 17,
                   "三维总装需包含 17 个场景条和对应链接")
    print(f"通过  {file.name}  内置图像 {len(images)}  条带 {len(strips)}", flush=True)


HERE = Path(__file__).resolve().parents[1]
PROJECT = "杭德市域铁路_写实版37秒"
DATA = json.loads((HERE / "frames.json").read_text(encoding="utf8"))
FRANGES = {f'{r["shot"]:02d}_{r["title"]}.blend': (r["first"], r["last"]) for r in DATA["assets"]}


def main():
    parser = argparse.ArgumentParser(description="只读核对 37 秒版原始 Blender 工程")
    parser.add_argument("profile", choices=("scene", "project", "covers", "master", "all"),
                        default="project", nargs="?")
    parser.add_argument("--work", type=Path, default=HERE / "work")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    work = args.work.resolve()
    project = work / PROJECT
    jobs = []
    if args.profile in ("scene", "project", "all"):
        jobs.extend((project / "01_三维场景" / name, "scene") for name in FRANGES)
        jobs.append((project / "杭德市域铁路_三维总装.blend", "assembly"))
    if args.profile in ("project", "all"):
        jobs.append((project / "杭德市域铁路_37秒剪辑.blend", "edit"))
    if args.profile in ("covers", "all"):
        for title in ("横版_晨光出弯.blend", "竖版_山间来车.blend"):
            jobs.append((work / "杭德市域铁路_横竖封面" / "设计源文件" / title, "cover"))
    if args.profile in ("master", "all"):
        jobs.append((work / "杭德市域铁路_37秒_后期母版" / "03_杭德市域铁路_母版剪辑.blend", "master"))
    for path, kind in jobs:
        ensure(path.is_file(), "缺少工程 " + str(path))
        print("检查", path.name, flush=True)
        audit(work, path, kind)
    print(f"全部通过，共 {len(jobs)} 个 Blender 工程。", flush=True)


if __name__ == "__main__":
    main()
