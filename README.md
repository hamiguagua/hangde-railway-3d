# 杭德市域铁路 · 从西湖，到莫干山下

![银黄四节车出弯，横竖版独立构图](preview/covers.jpg)

**开源版 · 37 秒 · 3840 × 2160 · 25 fps · 925 帧 · 17 个三维镜头 · 25 站短介绍**

从西湖的晨光出发，跟着银黄四节车驶过东苕溪，去浙江工业大学莫干山校区看一眼。最后三镜，列车在德清高铁站地下站台停稳、开门，镜头转到暮色中的国铁德清站。

[看 1080p](https://github.com/hamiguagua/hangde-railway-3d/releases/download/v1.0.0/02-HangDe-1080p.mp4)　·　[下载 4K 成片](https://github.com/hamiguagua/hangde-railway-3d/releases/download/v1.0.0/03-HangDe-4K.mp4)　·　[工程与素材](https://github.com/hamiguagua/hangde-railway-3d/releases/tag/v1.0.0)　·　[17 镜原生帧](docs/shots.md)　·　[全部附件](docs/downloads.md)

[中文图文手册 PDF](output/pdf/杭德市域铁路使用手册.pdf)　·　[许可与署名](RIGHTS.md)　·　[随工程手册](guide/README.md)　·　[前期版本手册](guide/history)　·　[发布文案参考](docs/publish.md)

## 先把模型转过来看

下载[仓库 ZIP](https://github.com/hamiguagua/hangde-railway-3d/archive/refs/heads/main.zip)，解压后双击根目录的 [`view3d.html`](view3d.html)。四个模型都在这个文件里，离线可用，无需 Blender。直接在 GitHub 点击 HTML 文件会进入源码页，需下载后用浏览器打开。

- 选 **07 列车**，隐藏“车体和车门”，看看座椅和驾驶台。选 **14 浙工大**，在底部切换校门全景和校名近景。
- 选 **15 地下站台** 看列车与站台门的关系。选 **17 地面站房** 看国铁德清站立面。
- 拖动旋转、滚轮缩放，双击复位。“简色”和“白模”用于看结构。预览省略了部分材质、灯光和周围环境，完整场景见 01。

## 第一次打开

- **只想改模型**　下载 [01 三维工程包](https://github.com/hamiguagua/hangde-railway-3d/releases/download/v1.0.0/01-HangDe-3D.zip) 并解压。用 Blender 4.5 LTS 打开 `01_三维场景/14_浙江工业大学.blend`，跳到 **725 帧**，按 `F12` 就能看到校门。
- **想把正片、剪辑和播放器一起搬到新电脑**　在 GitHub 选择 **Code → Download ZIP**，解压仓库，双击 `双击还原工程.cmd`，选 **1**。可自动下载，或将 01 到 04 放进 `downloads` 后离线还原。详见[新电脑安装与还原](docs/01-restore.md)。
- **只想换封面**　下载 [05 横竖版封面包](https://github.com/hamiguagua/hangde-railway-3d/releases/download/v1.0.0/05-HangDe-Covers.zip)。可直接发 JPG，或打开分层 PSD 调整副标题。

> 仓库 ZIP 包含代码、说明书和预览。大文件保存在两个公开 Releases 中，可直接下载，无需登录。原帧按镜头独立打包，仅做普通剪辑时无需下载。

## 使用说明书

| 目标 | 去哪里看 |
| --- | --- |
| 安装和恢复 | [01　还原菜单与命令行](docs/01-restore.md) · [逐项下载及校验](docs/downloads.md) |
| 修改三维画面 | [02　Blender 机位、渲染、续渲与 11 个入口](docs/02-blender.md) · [17 镜头表](docs/shots.md) |
| 修改站名、校园镜头和声音 | [03　字幕和后期剪辑](docs/03-edit.md) · [25 站文案与出入点](docs/stations.md) · [字幕文件](guide/project/03_字幕与时间表) |
| 发布横版和竖版 | [04　使用 4K 封面、PSD 和独立机位](docs/04-covers.md) · [横版](preview/landscape.jpg) · [竖版](preview/portrait.jpg) |
| 查看建模和参考资料 | [05　源码重建、素材出处和早期版本](docs/05-source.md) · [建模脚本](HD30-Real/src) · [实景索引](guide/references) |
| 排查问题 | [06　下载、黑屏、显存、字幕撤回与续渲](docs/06-help.md) |
| 利用原始 PNG | [07　按镜头下载和重新合成](docs/07-frames.md) · [原帧发行页](https://github.com/hamiguagua/hangde-railway-3d/releases/tag/v1.0.0-frames) |
| 核对完整性 | [08　工程检查、测试记录与复核命令](docs/08-validation.md) |

## 找到想改的那一镜

| 银黄四节车 | 浙工大站名墙 | 校园正门 |
| --- | --- | --- |
| ![车头出弯](preview/hero.jpg) | ![浙工大站](preview/station.jpg) | ![浙工大校门](preview/campus.jpg) |
| 07 · 289–357 帧 | 13 · 610–652 帧 | 14 · 653–744 帧 |

| 地下进站 | 车门开启 | 国铁德清站房 |
| --- | --- | --- |
| ![列车进站](preview/arrival.jpg) | ![站台开门](preview/open.jpg) | ![德清站房](preview/plaza.jpg) |
| 15 · 745–805 帧 | 16 · 806–848 帧 | 17 · 849–925 帧 |

[看全部 17 镜](preview/shots.jpg)　·　[成片与字幕效果](preview/film.jpg)　·　[白模与渲染对照](docs/08-validation.md)　·　[换用校园备用航拍](docs/02-blender.md)

## 用命令行开始

在仓库根目录执行。自动还原只用 Python 3.9 或更新版本自带的标准库。无需安装 GitHub CLI。`--list` 只显示体积，`--verify` 只核对已恢复的文件。命令默认离线，`--download` 才会下载。

```powershell
python restore.py project --list
python restore.py project --download
python restore.py project --verify
```

已还原的内容在 `work` 下，下载包保留在 `downloads` 下。脚本不会替换你已修改的文件。想从原生帧单独导出校门片段时，在完成上述步骤并安装 FFmpeg 后执行下面两行。

```powershell
python restore.py frames --shot 14 --download
python compose.py --shot 14 --width 1920
```

## 画面与资料的使用范围

本片为个人三维概念创作。线路导览和景物平行剪辑，竖版封面的塔影属于杭州意象。建筑、线位、光照和行车节奏经过艺术处理，实际乘车请以运营方信息为准。

公开版的站名墙与校门采用 Noto Sans SC 重新排字。第三方实景资料只提供出处及原站链接。参阅[重建范围](guide/project/04_说明与参考/三维重建与使用范围.txt)、[材质与植被来源](guide/project/04_说明与参考/三维材质与植被来源.csv)及[实景索引说明](guide/references/先读我.txt)。

## 许可

本项目的原创程序与脚本采用 [MIT](LICENSE)。作者有权授权的原创模型、场景、工程、封面和渲染画面采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt)。请保留署名、来源、许可和改动说明。Poly Haven 材质和植被等第三方资产保持各自原许可。详见[分项说明与署名示例](RIGHTS.md)。
