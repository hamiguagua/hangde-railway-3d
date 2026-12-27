# 05　源码、封面制作和实景参考

[首页](../README.md) · [还原工程](01-restore.md) · [三维渲染](02-blender.md) · [下载目录](downloads.md) · [故障排查](06-help.md)

## 先分清三类文件

| 想做的事 | 下载 | 要打开的位置 |
| --- | --- | --- |
| 保留成片机位、材质和最终造型继续改 | 01 | `杭德市域铁路_写实版37秒/01_三维场景` |
| 查看列车、学校和车站的建模代码，改参数做试验 | 09 | `HD30-Real/src`、`tex` 和 `campaign` |
| 查照片、报道和视频的原站地址 | 06 | `杭德实景参考库_37秒/素材出处.csv` |

仓库里的 [src](../HD30-Real/src) 和 [campaign](../HD30-Real/campaign) 可在线阅读和比较版本。09 同时带上场景所需的 31 个贴图和天空文件、树木几何及封面参数。声音分轨在 01 和 07。运行时编辑 **`work/HD30-Real` 里的工作副本**。单独下载仓库 ZIP 缺少这些大型输入。`HD30-Real` 是沿用的制作目录名，里面的 [route30.py](../HD30-Real/src/route30.py) 记录的是 37 秒、17 镜、925 帧的最终分镜。

## 从代码生成新场景

需要 Blender 4.5 LTS，`bpy`、`mathutils` 和 NumPy 使用 Blender 附带的解释器。先还原 09。以下示例在仓库根目录的 Windows PowerShell 中执行，安装位置请按本机实际情况调整。

```powershell
python restore.py source --download
$env:HD_BLENDER = 'C:\Program Files\Blender Foundation\Blender 4.5\blender.exe'
python build_scene.py --list
python build_scene.py 7
python build_scene.py 14
python build_scene.py 17
```

每次运行在 `work/HD30-Real/versions` 下新建一个文件夹，控制台最后一行显示新场景的位置。程序只生成模型、材质、相机和动画，跳过渲染。对自选还原路径加 `--work "E:\HD"`。若要渲图，打开生成的场景，跳到[镜头表](shots.md)里的有效帧，再按 F12。

脚本默认使用建模阶段参数与镜头核对表中的采样上限，第 7 镜使用 `nose=loft`。最终机位、车头、光线或备用相机可能经过进一步调整，无法据此保证和归档文件逐像素一致。要重现原片，请用 01 的已保存场景或 [12 的原始帧](07-frames.md)。

| 文件或目录 | 从哪里读起 |
| --- | --- |
| [route30.py](../HD30-Real/src/route30.py) | 镜头编号、英文代号、模块、帧区间和场景文件名 |
| [main.py](../HD30-Real/src/main.py) · [cinema.py](../HD30-Real/src/cinema.py) | 建场、材质、相机、打包纹理与保存 |
| [bend.py](../HD30-Real/src/bend.py) · [noseform.py](../HD30-Real/src/noseform.py) | 列车出弯、车头面罩与灯组 |
| [zjut.py](../HD30-Real/src/zjut.py) · [college.py](../HD30-Real/src/college.py) | 学校站名墙、雨后校门和教学楼 |
| [terminus.py](../HD30-Real/src/terminus.py) · [deqing.py](../HD30-Real/src/deqing.py) | 地下进站、车门与屏蔽门、国铁德清站外景 |
| `tex/scan`、`tex/sky`、`src/trees` | 物理材质、HDR 天空、树木数据，保留原目录 |
| [05_渲染工具](../guide/project/05_渲染工具) | 正片批量渲染、续渲、字幕生成、画面调色与视频合成 |

开源版的 `main.py` 在保存时要求指定 `candidate`，避免直接写回正片。`build_scene.py` 自动为每次实验建立新目录。重新生成文字需要本机 Windows 字体，正常打开和渲染 01 的既有模型无需另装这些字体。

### 站名墙与校名如何修改

公开版将车站图形与校名改为独立制作的立体字。`src/open-signs.json` 已提供用到的字形轮廓，建场时由 `engrave.py` 挤出。站名墙的位置和字距由 `zjut.py` 控制，校门文字由 `uni.py` 和 `gateway.py` 控制。图形源自几何轨道符号，不需下载任何校徽、照片或原始题字。

维护字形时使用 [make_signs.py](../tools/make_signs.py)，需要本地 Noto Sans SC 可变字体、fontTools 和 skia-pathops。下面生成另一份文件供检查，原始文件会保留。安装依赖需要联网。

```powershell
python -m pip install fonttools skia-pathops
python tools/make_signs.py "C:/Windows/Fonts/NotoSansSC-VF.ttf" "signs-test.json"
```

将新轮廓放入单独的 09 工作副本，替换其中的 `src/open-signs.json`，再用 `build_scene.py 13` 和 `build_scene.py 14` 验证。保留轮廓合并步骤可避免汉字交叉笔画生成重叠面。若改动字符，还要同步调整字符表和每字位置。

## 从头制作两个封面

只改封面优先使用 [05 包的 PSD 或两份 Blender 工程](04-covers.md)。下面是维护摄影机和排版工具的高级用法。**生成脚本会写回封面目录中的同名文件**，先在独立的实验目录还原 01、05、09。保留 `work` 里的正式版本。

```powershell
python restore.py scene --dest lab --download
python restore.py covers --dest lab --download
python restore.py source --dest lab --download
Set-Location -LiteralPath .\lab\HD30-Real\campaign
```

1. [photograph.py](../HD30-Real/campaign/photograph.py) 取正片第 1、7 镜中的资产，读取 [coverMaster.json](../HD30-Real/campaign/work/coverMaster.json)。原始参数包含 Dawn 和 Valley 两套构图，图像长边 3840、采样上限 224。此步骤会重新渲染两张图。只研究排版时，可把 05 包中的两张无字原图分别复制成 `frames/Dawn.png` 和 `frames/Valley.png`，省去这一步。
2. [design.cjs](../HD30-Real/campaign/design.cjs) 用 `设计源文件/杭德市域铁路_书法片名.png` 合成题字，另外排副标题、印章并生成图层。[press.cjs](../HD30-Real/campaign/press.cjs) 组装 PSD 和预览。
3. [check.py](../HD30-Real/campaign/check.py) 用两个机位小图检查封面，脚本原设定使用 NVIDIA OptiX。最后 [publish.cjs](../HD30-Real/campaign/publish.cjs) 检查本地尺寸、JPG 和重开误差，不会把图片发到社交平台。

在独立的 `campaign` 目录运行，对应的 Blender 执行路径沿用本章前面设置的 `HD_BLENDER`。以下为可选命令。只复用底图时可跳过第一行。安装 Node.js 依赖时需要联网，使用本机可用的 npm。字体加载路径见 `design.cjs`，缺少字体时请先指定本地许可字体。归档中没有捆绑系统字体或第三方运行环境。

```powershell
& $env:HD_BLENDER -b --factory-startup --disable-autoexec --python-exit-code 1 -P .\photograph.py -- coverMaster.json
npm.cmd install --no-save --package-lock=false sharp@0.35.5 "@napi-rs/canvas@0.1.100"
npm.cmd install --prefix .\tools --no-save --package-lock=false ag-psd@34.3.0
node design.cjs Dawn:3:out Valley:3:out
node press.cjs
& $env:HD_BLENDER -b --factory-startup --disable-autoexec --python-exit-code 1 -P .\check.py
node publish.cjs
```

## 查找实景出处

打开[实景出处索引](../guide/references/素材出处.csv)即可检索，不依赖任何程序。浏览器上也可下载 06，其中有 5 份 CSV 和一份说明。

- 先看[17 镜参考编号](../guide/references/17个镜头与参考编号.csv)。A、B 对应车身和车内，C 为车站标识，D 为桥梁与沿线，E 为浙工大，F 为两地景观，H 为德清站。
- [出处总表](../guide/references/素材出处.csv)有 162 条记录，包括 128 条图片资料、9 条视频报道和 25 条网络视频线索。[作者表](../guide/references/网络视频与作者.csv)是其中 25 条网络视频的补充信息。它们都只提供题材、作者或发布机构以及原站入口。
- [建模依据](../guide/references/建模参考网址.csv)按 91 个编号列出原发布页，T 组对应车站位置及隧道资料。检索 Z01 可找到校方网站。开源版的校名由字体重新排制。
- 这些链接指向外部站点，可能改版或失效。使用任何第三方图片或视频前，请回到原站核实许可。

## 历史手册和许可

查看[60 秒分镜与 30 秒初版的中文说明](../guide/history)。早期说明中的历史载体和实景附件没有纳入开源版。当前版包含 17 个独立镜头。参考数据与三维工程的许可不同，详情见[许可与署名](../RIGHTS.md)和[三维材质出处](../guide/project/04_说明与参考/三维材质与植被来源.csv)。
