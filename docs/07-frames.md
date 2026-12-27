# 07　用原生 4K 帧重新出片

[首页](../README.md) · [原帧下载区](https://github.com/hamiguagua/hangde-railway-3d/releases/tag/v1.0.0-frames) · [按镜头选择](shots.md) · [还原步骤](01-restore.md)

![第 14 镜，浙江工业大学莫干山校区](../preview/campus.jpg)

## 只取需要的画面

原始画面是 Blender Cycles 输出的 3840 × 2160、8 位 RGB PNG 序列，每秒 25 张。它们已经过三维场景的显示变换，尚未叠加片名、站名和后期调色。画面内的车头屏、站名墙和校名属于三维内容。序列不含声音、景深通道或独立材质通道。

每一镜都是独立的 ZIP 包，合计 **925 张、8.63 GB**。和主工程分开发行，`all` 只下载主发行版。可在[镜头表](shots.md)直接点击单镜下载，也可双击还原菜单，选 **F** 后输入镜头号。留空即选择全部镜头。网页下载的 ZIP 直接解压到 `work`，保留里面的 `HD30-Real/raw` 目录和 4 位编号。

## 浙工大镜头示例

校名墙在第 13 镜，校门在第 14 镜。下面只下载校门一段，含首尾共 **92 帧、3.68 秒**。在仓库根目录打开 PowerShell。公开版可直接用 Python 下载。离线用法见[第一章](01-restore.md)。

```powershell
python restore.py frames --shot 14 --list
python restore.py frames --shot 14 --download
python restore.py frames --shot 14 --verify
```

打开 `work/HD30-Real/raw`，从 `HD_0653.png` 至 `HD_0744.png`。在剪辑软件中选择第一张，以“图像序列”导入，解释为 25 fps。时间线入点为 `00:00:26:02`，出点为 `00:00:29:19`。已有其他镜头时，注意限制序列长度到 92 帧。保留主时间线的声音可避免片段接缝产生音量变化。

## 一条命令合成带字幕短片

需要 01 的后期工具、音轨和字幕，以及支持 libx264 的 FFmpeg。先按[环境设置](02-blender.md)让程序找到 FFmpeg。无需启动 Blender。`scene` 与 `project` 均提供这些文件，已有其一可以跳过第一行。

```powershell
python restore.py scene --download
python compose.py --shot 14 --check
python compose.py --shot 14 --width 1920
python compose.py --shot 14 --width 3840 --clean
```

默认保存在 `work/杭德市域铁路_写实版37秒/本机输出/原帧合成`。`shot14-1920-titles.mp4` 带站点字幕，`shot14-3840-clean.mp4` 无叠加字幕。两者均有环境、列车和器乐声。单镜导出时声音在两端做短淡化。只想改镜头时，可以用无字幕版的画面，沿用剪辑工程中的声音和字幕。

## 重出全片

```powershell
python restore.py frames --download
python restore.py frames --verify
python compose.py --check
python compose.py --width 1280 --out "work/预览/全片预览.mp4"
python compose.py --width 3840 --out "work/交付/有字版.mp4"
python compose.py --width 3840 --clean --out "work/交付/无字版.mp4"
```

`compose.py` 只执行指定的一次合成。它调用还原工程 `05_渲染工具/encode.py` 的原有调色、字幕和混音。每次都从原 PNG 开始，分辨率支持 1280、1920、3840 三种宽度。输出是 H.264、AAC、Rec.709 SDR、25 fps。不同版本的 FFmpeg 或编码设置可能影响画质及文件大小。若需要原交付字节，请直接取 02、03、04 成片或 08 母版。

| 参数 | 用途 |
| --- | --- |
| `--work "E:\HD"` | 与 `restore.py --dest` 相同，指向还原后几个项目目录的共同上级 |
| `--frames-dir "E:\调整帧"` | 指向编辑后的 PNG 目录。保持尺寸、连续帧号与文件名。建议从副本操作 |
| `--out "E:\输出\校园-v2.mp4"` | 自定义新文件名。目标已存在时会停止 |
| `--ffmpeg "D:\工具\ffmpeg.exe"` | 指向自己的 FFmpeg |
| `--check` | 先检查需要的帧文件是否齐全和编码器路径。逐帧内容校验请用 `restore.py frames --verify` |

**调整颜色时请选一套流程。** 用剪辑软件直接调 PNG，可完全自行设定色彩。使用 `compose.py` 则会套用原工程的光晕、色彩和颗粒。已经调过色的无字幕视频可以直接进入剪辑时间线，避免再经过同一套调色。
