---
name: product-launch-film
description: >-
  Create a product launch film for an app or software feature from real UI
  captures, recordings, or a runnable project. Use for kinetic typography,
  3D device shots, light-to-dark transitions, beat-synced sound and frame
  review. 适用于产品发布片、App 宣传片和软件演示短片。默认 18 秒、16:9、1080p60。
license: MIT
---
# Product Launch Film

为软件或 App 制作一支 **18 秒、16:9、1080p60** 的发布片。先选一个观众能看懂的变化，沿用同一份输入，一直拍到用户拿到结果。默认采用 Gemini / Apple 发布片常见的动态文案、完整设备和明暗两幕。用户指定的片长、画幅、品牌规范与交付格式优先。

开工前核对产品或可运行项目、可用素材、观众、想让观众记住的一件事。优先使用演示账户和获准使用的素材，去除私人数据、凭证、通知与无关窗口。缺少真实画面时，先交付分镜并说明缺哪一幕，不能把虚构功能拍成实机演示。

这是制作指南。下文文件名指每个项目需要创建的文件。开始渲染前先检查 Chromium、浏览器自动化工具、Python、NumPy、FFmpeg 与 ffprobe。工具缺失时优先使用已有等效工具，明确说明实际完成了哪些输出与检查。

---

## 一、画面与节奏

1. **两幕明暗极性反转（Light → Dark Polarity Flip）**
   - **前半段（0–10.4s）通透纯白大留白**：以 `#F8F8FC` 柔光白底配合柔和品牌色渐变光晕，营造轻盈、呼吸感强的视觉空间，用来讲清「用户痛点 → 产品核心转化机制 → 实机核心交互」。
   - **转折点（10.42–10.97s）暗圆扩散反转**：从画布中心以 `easeInOutCubic` 扩散 `#08080D` 深邃黑曜石圆幕，无白闪、无硬切地翻转进入暗黑模式。
   - **后半段（11.0–18.0s）暗黑高光收尾**：用深色高对比度凸显系统级联动、核心成果或全景能力，最后以高记忆点金句与干净的品牌标志定格收尾。

2. **极简动态文案穿插（Kinetic Typography）**
   - 文字处理、效率工具、生活管理类 App **必须配文案**，靠短句字卡带节奏、点透价值。
   - 每句控制在 **4–10 个字**；核心动词或价值词用品牌色渐变高亮（例如蓝→紫→橙）。
   - 入场同时驱动 `translateY(34px → 0)` 与 `letter-spacing(0.10em → 0.02em)` 收紧，退场干脆（`easeInCubic`），绝不做拖泥带水的淡入淡出。

3. **全景、中景与 3D 空间层次（拒绝全程贴脸特写）**
   - 严禁全程放大局部 UI 导致看不到全景，也严禁在死黑背景中间放一台孤立小设备。
   - 使用**完整无裁切的 3D 旋转机身**搭配悬浮 3D UI 卡片、散落真实素材与柔和地面投影，在 1920×1080 画布中保留充足留白与纵深层次。

4. **真实产品闭环 + 原生 4× 超清素材**
   - 动手前必须先摸清目标产品的真实功能、配色、Logo 与「输入 → 处理 → 产出 → 反馈」完整流程。
   - 全片必须使用**同一组连贯的业务数据**走完闭环，不能东拼西凑孤立截图。
   - UI 与核心卡片优先使用**原生 4× 素材**（如无头浏览器 `deviceScaleFactor: 4` 截取或真实高清原片）。按最大入镜尺寸检查清晰度，避免将低清截图或压缩图放大。

5. **物理缓动与零硬切铁律**
   - 严禁呆板线性运镜（`linear`）、零帧硬蹦（0-frame pop-in/pop-out）与穿模遮挡。
   - 统一使用物理曲线：
     - 入场：`easeOutQuint` (`1 - (1-x)^5`)
     - 退场：`easeInCubic` (`x^3`)
     - 运镜/转场/暗圆：`easeInOutCubic`
     - 轻弹悬浮卡片：`easeOutBack` (`c1 = 1.15`)
     - 呼吸漂浮：`Math.sin(t * freq)` 微幅浮沉
   - 手机屏幕内跨页面切换必须用双图层（`.sa` / `.sb`）做 `0.35s–0.45s` 交叉淡化，绝不硬跳。

---

## 二、18 秒标准分镜骨架（1080 帧 @ 60fps）

按目标产品替换具体文案与真实画面，保持整体节拍与呼吸感：

| 时间轴 | 幕次 | 文案节拍 | 画面与构图 |
|---|---|---|---|
| `0.15–1.42s` | 白底开场 | 痛点引子（3–5 字，如「出发前，」） | `#F8F8FC` 通透白底 + 缓慢漂移的品牌色柔光晕，字距收紧入场 |
| `1.30–2.62s` | 痛点具象化 | 痛点提问（5–8 字，动词渐变高亮） | 5–6 个真实业务碎片/原始素材在 3D 空间微虚化漂浮散落 |
| `2.60–4.62s` | 核心转化机制 | 无文字（纯视觉演进） | 左侧 3D 原始输入卡片 + 品牌色扫描光束扫过 → 关键信息高亮 → 3 张悬浮要素卡飞出并汇聚成右侧 4× 成品卡片翻转扫光 |
| `4.85–5.90s` | 转折字卡 | 一句话点明转化结果（6–8 字） | 居中大字卡，重点词渐变高亮 |
| `5.75–10.42s` | 实机核心闭环 | 左侧小标题 + 一行副标（两段切换） | 完整无裁切 3D 旋转 iPhone 演示真实 4× UI 交互；中段机身平滑左移 + 屏幕双层淡切进入下一核心模块，右侧依次弹出 3 张悬浮真实产出卡片 |
| `10.42–10.97s` | 明暗极性反转 | 无文字 | `10.04–10.41s` 悬浮文字与卡片先以 `easeInOutCubic` 柔和退净；**3D 手机保持 100% 实色在屏**，由 `#08080D` 暗色圆幕从中心平滑扩张吞没（零白闪） |
| `10.72–11.88s` | 暗黑转场字卡 | 高光场景/核心卖点（6–9 字） | 深邃黑曜石底 + 柔和深色光晕 |
| `11.80–13.85s` | 暗黑高光特写 | 顶部一行极简说明 | 核心亮点实机演示（如系统级联动/原文高亮对照/关键洞察），配左侧悬浮状态胶囊 + 右侧 3D 卡片呼应 |
| `13.80–15.22s` | 全局全景收束 | 顶部品牌能力总括（6–9 字） | 三机并列或宽景全景展示完整产品矩阵/成果数据 |
| `15.15–16.72s` | 品牌金句 | 一句强记忆点收尾（8–10 字） | 居中大字，**完整清晰定格至少 0.6s** 再优雅退场 |
| `16.62–18.00s` | 标志定格 | 真实 App Icon + 品牌名 + 一行定位 | 居中微光定格至 `18.000s` 结束 |

---

## 三、底层工程架构与成片步骤

### 1. 目录组织（避开易被清理的 `dist`/`build`/`out` 目录）
为每个项目建立独立工作目录（例如 `launch-film/`），保留输入原件。
- `img/`：原生 4× 实机序列帧（`img/<seq>/0000.jpg` + `seq.js` 时间戳映射表）、4× 独立卡片与真实 Logo
- `scene/index.html` & `scene/main.js`：确定性时间轴 3D 渲染场景
- `render_seg.py`：分段无头 Chromium 渲染器
- `sfx_synth.py`：124 BPM 程序化踩点音效合成器
- `finalize.py`：ffmpeg 母带封装 + 质检拼图与关键帧导出
- `deliverables/`：最终成片、拼图与关键帧

### 2. 确定性 HTML/CSS 3D 渲染引擎（核心原理）
用时间函数驱动每一帧。重复跳到同一个时间点时，位置、字距、光照与屏幕内容都应一致。固定随机种子，暂停独立运行的动画，视频素材等待目标帧解码完成。
- 整个场景写成 `1920×1080` 固定画布的 HTML/CSS 3D 页面，暴露 `window.seek(t)`（`t = frameIndex / 60`）。
- **3D 手机机身构造**：用 7 层 `translateZ(-k * 1.6px)` 叠出金属边框厚度 + 实体侧键 + 动态高光层 `.glare`（随 `rotateY` 同步移动 `backgroundPosition`）+ 双图层屏幕 `.sa`/`.sb` 实现无缝交叉淡化。
- **防白闪明暗反转写法（必守）**：
  ```js
  // 在 seek(t) 中调用。darkEl 覆盖 whiteEl，两层都铺满 1920×1080 画布。
  const u = Math.max(0, Math.min(1, (t - 10.42) / (10.97 - 10.42)));
  const fr = u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2;
  darkEl.style.clipPath = fr >= 1 ? 'none' : `circle(${fr * 1150}px at 960px 560px)`;
  darkEl.style.visibility = fr > 0 ? 'visible' : 'hidden';
  whiteEl.style.visibility = fr >= 1 ? 'hidden' : 'visible';
  ```
  同时确保 `10.04–10.41s` 只柔和收回文字与辅助卡片，**主手机在 `10.42–10.97s` 期间保持 `opacity: 1` 不消失**，完全由上层 `darkEl` 的圆幕自然覆盖。
- **零缺字与零闪烁保障**：初始化时 `await document.fonts.ready` 并显式 `document.fonts.load('700 84px "Noto Sans CJK SC"', '<全片用到的文字>')`；每帧 `seek(t)` 末尾 `await Promise.all(pendingImgDecodes)` 确认所有图片解码完成再截图。

### 3. 分段并行渲染（`render_seg.py`）
将 1080 帧按全局帧号切为 8 段（每段 135 帧，首帧为 0，末帧为 1079）。按机器资源控制并发数。各段使用同一时间基准，局部修改只需重渲受影响的段。
- 用本地静态服务器从项目目录提供场景和素材，仅监听回环地址。保持浏览器沙箱开启，按需使用 `--force-color-profile=srgb` 与 `--font-render-hinting=none`。
- 视口：`1920×1080`，`device_scale_factor=1`
- 每帧执行 `await page.evaluate("(t) => window.seek(t)", i / 60)`，截图写入 MJPEG（`type='jpeg', quality=97`）。按段号顺序将各段 JPEG 字节流拼成 `render/all.mjpeg`。

### 4. 124 BPM 程序化踩点音效合成（`sfx_synth.py`）
使用 Python + NumPy 生成 `48 kHz` 立体声 `audio/sfx_raw.wav`（无配音）：
- **白底半场（0–10.4s）**：轻盈大七和弦 Pad + 16 分/8 分音符 Pluck 旋律（左右声道微摆）+ 轻柔 Kick/Hi-Hat。
- **暗黑半场（10.5–16.6s）**：深沉小调 Pad + 扎实 Kick/Sub Bass + 反拍 Clap + 紧凑 Hi-Hat Groove。
- **精准视觉踩点 SFX**：按分镜秒数 `t` 精确叠加：
  - 字卡入场：`glass` / `pluck` 轻鸣
  - 扫描光束：`sweep` 频率扫频（1400 → 4000 Hz）
  - 卡片弹出/飞入：`whoosh` 噪声气流感 + 递进音高 `glass`
  - 屏幕点击/状态切换：短促 `tick`（3000–3600 Hz）
  - 10.42s 明暗反转：`whoosh` 上冲 + 低频 `kick` + `sub(41Hz)` 重击
  - 16.62s 标志定格：低频落点 + 四音 `glass` 分解和弦 + 尾音 0.15s 渐出
- 用 ffmpeg `acompressor` + `alimiter` + `loudnorm` 处理为 `audio/sfx_master.wav`，目标响度 **−14 LUFS（允许 −13.5 ~ −14.5）**，真峰值 **≤ −1.0 dBTP**。

### 5. 母带级封装（`finalize.py`）
拼接 8 段 MJPEG（断言总帧数严格为 `1080`）并与 `sfx_master.wav` 封装。先创建 `deliverables/` 并选择未使用的输出名。以下参数适用于上述 18 秒母带。
```bash
ffmpeg -n -f image2pipe -framerate 60 -c:v mjpeg -i render/all.mjpeg -i audio/sfx_master.wav \
  -map 0:v -map 1:a \
  -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos,format=yuv420p" \
  -c:v libx264 -profile:v high -preset slow -crf 16 -pix_fmt yuv420p -r 60 \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 \
  -x264-params "colorprim=bt709:transfer=bt709:colormatrix=bt709:range=tv" \
  -c:a aac -profile:a aac_low -b:a 320k -ar 48000 -ac 2 \
  -t 18.000 -movflags +faststart deliverables/launch-film-1080p60.mp4
```
封装后另行导出 `contact_sheet.jpg`（每 0.5s 一格 + 末帧，6 列排版）及关键转场单帧供目视核对。

---

## 四、强制质检流程（交付前全部通过）

1. **技术规格校验**：用 `ffprobe` 与 `ffmpeg ebur128` 确认 `18.000s`、`1080` 帧、`1920×1080`、`60/1 fps`、`yuv420p` TV `bt709`、响度约 −14 LUFS、真峰值 ≤ −1.0 dBTP。
2. **帧间连续性校验**：对全片解码帧跑帧间差分，重点抽查 `10.0–11.0s` 的明暗反转。暗幕覆盖时背景亮度应平滑下降，进入暗场后的文字入场可以带来小幅回升。逐帧检查异常亮度尖峰，排除白闪、空场和单帧跳变。
3. **静态目视校验**：用图像查看工具逐一检查 `contact_sheet.jpg` 与转场关键帧，确认无错别字、无缺字方块、无文字裁切遮挡、手机机身完整不裁边、UI 锐利清晰、收尾金句停顿足够读完。
4. **动态视频审片**：按正常速度带声音播放最终 MP4，检查明暗转场、机身移动、卡片入场与声音落点。逐帧复查可疑区间，修复后复验受影响的段和接缝。若环境仅能抽帧，说明动态表现和音画同步尚待确认。
5. **成品归档**：把成片、拼图、关键帧和检查结果放进项目交付目录。若用户指定不同片长或帧率，按实际时间轴换算所有帧号与检查区间，写明最终规格。
