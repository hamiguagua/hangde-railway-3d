# 01　把工程还原到自己的电脑

[返回首页](../README.md) · [查看每个附件](downloads.md) · [下一章，Blender 与渲染](02-blender.md)

## 先选用途

只看影片，下载 [1080p 成片](https://github.com/hamiguagua/hangde-railway-3d/releases/download/v1.0.0/02-HangDe-1080p.mp4) 就可以。需要改模型、灯光和镜头时，下载 [01 三维工程](https://github.com/hamiguagua/hangde-railway-3d/releases/download/v1.0.0/01-HangDe-3D.zip)，解压后可以直接打开任一场景。

| 要做的事 | 菜单编号 | 命令行选项 | 下载附件 |
| --- | --- | --- | --- |
| 按原结构恢复正片、剪辑和播放器 | 1 | `project` | 01、02、03、04 |
| 三维建模、重新渲染、轻量预览 | 2 | `scene` | 01 |
| 横竖版封面、PSD、无字图 | 3 | `covers` | 05 |
| 查照片、视频与报道的出处 | 4 | `reference` | 06 |
| 后期剪辑和 ProRes 母版 | 5 | `master` | 07 和 08 的全部 8 卷 |
| 开发脚本、材质与植被 | 6 | `source` | 09 |
| 只要 4K 无叠加字幕视频 | 7 | `clean` | 04 |
| 恢复上面所有组合 | 8 | `all` | 全部 16 件 |
| 只看 1080p | 9 | `watch` | 02 |
| 只看 4K | 0 | `movie` | 03 |
| [按镜头取原生 4K 帧](07-frames.md) | F | `frames` | 单独发行的 12 号包，按需选择 1 至 17 镜 |

**第一次用建议选 1。** 01 内含 17 个场景、完整字幕图层、独立音轨、轻量 MP4、浙工大备用航拍和渲染工具。剪辑版 Blender 还要用到 04。播放器切换 4K 的两个版本时需要 03、04。只下载 01 时可以直接打开里面的轻量 MP4。

## Windows 双击还原

1. 进入 [仓库首页](https://github.com/hamiguagua/hangde-railway-3d)，选择 **Code → Download ZIP** 并完整解压。建议放在 `D:\HangDe` 等简短、可写的路径。找到含 `README.md` 和 `restore.py` 的目录。
2. 双击 `双击还原工程.cmd`。先选编号查看附件体积，再决定是否下载。还原程序只需要 Python 3.9 以上的标准库。启动器会检查 `HD_PYTHON`、Blender 4.5 的随附 Python 和常用 Python 安装位置。
3. 选操作 **1** 直接从公开发行版下载并还原，无需 GitHub 账号。也可以在 [主发布页](https://github.com/hamiguagua/hangde-railway-3d/releases/tag/v1.0.0) 或[原帧页](https://github.com/hamiguagua/hangde-railway-3d/releases/tag/v1.0.0-frames) 手动下载相应附件，原名放入 `downloads` 文件夹，再选操作 **2** 离线还原。附件保持压缩状态即可。
4. 看到“校验通过”后打开 `work`。以后再次运行可以补齐其他组合，已存在且校验一致的文件会保留。操作 **3** 只检查已还原的文件。

下载和解压会同时占用空间。正片组合建议留出 6 GB。主发行版全套建议 16 GB。原生帧单独发行，`all` 不包含它们。若同时保留全部原帧包和解压结果，两个发行版合计建议预留 36 GB。另做一次 4K 全片渲染时，建议再留 25 GB 或更多。

> GitHub 的 **Download ZIP** 和自动生成的 **Source code** 只包含仓库本体。大容量文件在 Releases 的附件区。公开版只含实拍出处索引，原始网页由第三方维护。

## 在命令行中恢复

已下载仓库 ZIP 时，进入解压后的文件夹，直接从第四行开始。使用 Git 的用户可以用第一行的 HTTPS 地址克隆。Python 仅使用标准库。

```powershell
git clone https://github.com/hamiguagua/hangde-railway-3d.git
Set-Location -LiteralPath .\hangde-railway-3d
python --version
python restore.py project --list
python restore.py project --download
python restore.py project --verify
```

如仅有 `python3`，将 `python` 替换为 `python3`。命令行默认离线，只有 `--download` 会访问 GitHub。自动下载默认走匿名 HTTPS。如果本机习惯使用 GitHub CLI，可另加 `--gh "D:\Tools\gh.exe"`。手动下载的包可以使用下方命令检查和还原。

```powershell
python restore.py master --cache "E:\HD-Zips" --check-cache
python restore.py master --cache "E:\HD-Zips" --dest "E:\Footage"
python restore.py master --dest "E:\Footage" --verify
```

`--cache` 指定下载附件所在目录，`--dest` 指定解压和合并的目标。程序先核对附件大小和 SHA-256，然后解压、按编号连接母版分卷，最后再次校验成品文件。现有文件内容与原版不同时会停止，不会覆盖你的修改。要重新拿一份原版，请指定空目录。

## 完全手动恢复 37 秒正片

解压 01，找到 `杭德市域铁路_写实版37秒`。按下表放置三个下载文件并改名，保留中文目录。Windows 建议先在资源管理器中显示文件扩展名。

| 下载文件 | 从上面这个文件夹算起的相对位置 |
| --- | --- |
| `02-HangDe-1080p.mp4` | `杭德市域铁路_37秒_1080p.mp4` |
| `03-HangDe-4K.mp4` | `杭德市域铁路_37秒_4K.mp4` |
| `04-HangDe-4K-Clean.mp4` | `02_后期/杭德市域铁路_37秒_4K无字幕.mp4` |

双击 `index.html`，点时间轴中的站名，切换有字与无字，暂停后左右方向键逐帧查看。想看几何细节，点“旋转看模型”或打开 `04_说明与参考/三维模型查看.html`。浏览器需支持 WebGL 2。更多情况见[排查指南](06-help.md)。

## 只换电脑或硬盘

复制整个已还原文件夹即可。工程内的媒体使用相对路径，Blender 场景内置贴图。新电脑按[环境设置](02-blender.md)指定自己的程序位置。若要保留一次未渲完的任务，把对应的 `本机输出` 和 `job.json` 一起复制，并保持源场景不变。


## 下载时网络中断

使用默认的匿名下载时，同一轮下载会对临时网络故障最多重试两次。服务器支持分段时，工具会继续读取剩余字节。若服务器返回整份文件，就从该附件开头重试。程序退出后只保留已完成并通过校验的附件。重开工具并选择相同组合即可补齐其余附件。

如果文件名已存在但校验失败，请把有问题的文件移动到其他位置，再用 `--download` 补齐。程序不会覆盖它。已修改的工程也请另存副本，或用 `--dest` 选择另一个空目录接收原版。
