# chain-game-lite

`chain-game` 的**压缩版**构建仓库：不动主仓库，从 `robloxdew/chain-game` 的 Release 里取 `chain.zip`，按网页版那套参数重新导出四端。

## 压缩了什么

| 项目 | 原值 | 压缩版 |
| --- | --- | --- |
| 贴图 | 默认无损/VRAM | `compress/mode=1`，`lossy_quality=0.5` |
| glTF 切线 | `ensure_tangents=true` | false |
| 光照烘焙 UV2 | `light_baking=1` | 0 |
| LOD | `generate_lods=true` | false |

纯贴图项目用不上切线/LOD/烘焙着色器，去掉只减小体积。实测网页版同一套参数把 pck 从 1.11 GB 压到 340 MB。

## 怎么跑

Actions → **Build Lite (压缩版四端)** → Run workflow，三个参数：

- `source_tag`：取哪个版本的 chain.zip，默认 `v2.5.6`
- `release_tag`：压缩版发布到哪个 tag，默认 `lite-v2.5.6`
- `lossy_quality`：贴图质量，默认 `0.5`（想要更小可试 0.4）

产出统一挂到本仓库的 Release：

- `chain-lite.apk`（Android arm64）
- `chain-lite.ipa`（iOS 无签名）
- `chain-lite-windows-x86_64.zip` / `chain-lite-windows-x86_32.zip`
- `chain-lite-linux-x86_64.tar.gz` / `chain-lite-linux-arm64.tar.gz`

## 注意

- 压缩版是**独立打包**，签名不同，安卓不能覆盖安装原版 APK。
- iOS 是无签名 IPA，需自签（Sideloadly / AltStore）。
- 贴图有损会带来轻微画质下降，模型和动画关键帧不受影响。
