<p align="center">
  <img src="docs/media/cover.webp" width="100%" alt="Product Launch Film · Agent Skill · 18 秒 · 1920 × 1080 · 60 FPS">
</p>

<h1 align="center">用 18 秒讲清一个功能</h1>

<p align="center">
  给 Agent 一段录屏、一组截图或可运行的项目。<br>
  从分镜到配乐，做一支能放上首页的产品发布片。
</p>

<p align="center">
  <a href="#开始使用"><strong>开始使用</strong></a> ·
  <a href="https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/huefold-1080p60.mp4">有声样片 ↗</a> ·
  <a href="SKILL.md">SKILL.md</a> ·
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/huefold-1080p60.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="docs/media/still.webp">
      <img src="docs/media/huefold.webp" width="100%" alt="Huefold 样片。晚霞插画分出五枚色卡，手机里复制的配色出现在唱片、旅行杂志和咖啡馆海报上。">
    </picture>
  </a>
  <br>
  <sub>Huefold　·　原创概念样片　·　静音循环　·　<a href="examples/huefold.html">动画源码</a></sub>
</p>

**一张晚霞，能做出什么？** 样片里的虚构取色工具 Huefold 只演示了一个动作。点下「复制配色」，刚才天空里的蓝、珊瑚红和浅黄，就成了唱片封套、杂志和海报的主色。镜头多留了三秒，让人看见复制之后能做的事。

## 开始使用

在项目目录运行以下命令，按提示选择要使用的 Agent。

```bash
npx skills add chongchonghaoman/product-launch-film
```

也可以下载 [轻量安装包](https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/product-launch-film.zip)，把解压出的 `product-launch-film` 文件夹放进 Agent 的技能目录。只想试一次，直接把 [SKILL.md](SKILL.md) 和素材一起发给 Agent 即可。

### 复制这段话，换成你的产品

> 用 `$product-launch-film` 给我的笔记应用做一支 18 秒横屏发布片，放在产品首页。<br>
> 素材在 `./demo/`，包括一段录屏、三张高清界面和 Logo。<br>
> 拍清楚一件事，用户把一段笔记变成复习卡，翻开答案后，还能点回原文里的那句话。<br>
> 全程用同一段笔记。保留一次完整的手机操作，最后让原句和答案同时出现。<br>
> 用中文短句，不加旁白。交付 1080p60 有声 MP4、分镜拼图和可编辑工程。

**Product Launch Film 是一份给 Agent 的制作指南。** 它把分镜、运镜、音效和验片步骤写在一个 Markdown 文件里。只写分镜时，能读文件的 Agent 就能用。要导出视频，Agent 还需要运行代码、渲染浏览器画面和调用 FFmpeg 的权限。

## 10.42 秒，手机为什么没消失？

手机、文字和色卡一起消失，观众会先看到一帧空白。这里让文字与色卡先离开，手机留在原位。深色圆幕从中心展开，直到盖住四角，下一幕才接管画面。

<p align="center">
  <img src="docs/media/iris.webp" width="100%" alt="转场逐帧对照。10.42 秒手机还在，10.67 秒圆幕覆盖手机，10.97 秒进入暗场。">
</p>

这也是整支片子的分界线。前半段回答「它怎么用」，后半段回答「我能用它做出什么」。

| 时间 | 镜头里发生的事 | 换成你的产品时 |
| :--- | :--- | :--- |
| `00.00–02.26` | “Keep the sunset.” | 用一句话说出用户的愿望。 |
| `02.26–05.73` | 扫过晚霞，五枚色卡依次浮现 | 把原始输入和第一次结果放在同一画面里。 |
| `05.73–10.42` | 手机转入，点击复制，色卡移出屏幕 | 选一个关键动作，拍到界面给出反馈。 |
| `10.42–15.17` | 圆幕展开，三件作品沿用刚才的配色 | 把成果放到使用场景里，保留能认出的细节。 |
| `15.17–18.00` | “One sky. Many lives.” 随后定格品牌 | 给观众读完一句话的时间，最后再落标。 |

## 拆开样片，自己改

下载 [单文件动画](https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/huefold.html) 后用浏览器打开。点击画面暂停，拖动进度条查看转场。这个版本没有声音，插画、概念界面与动效都在同一份 HTML 里。

| 想改什么 | 从哪里开始 |
| --- | --- |
| 配色、图案和文案 | [huefold.html](examples/huefold.html) 里的 `colors`、`#coast` 和字卡 |
| 镜头、转场和停顿 | 同一文件里的 `window.seek(t)`，用秒定位到任意一帧 |
| 帧序列与视频编码 | [render.cjs](examples/render.cjs) 按全局帧号分 8 段渲染，再合成 60 fps 视频 |
| 节拍和转场音效 | [score.py](examples/score.py) 合成 124 BPM 立体声配乐，按镜头时间加入音效 |

<details>
<summary><strong>在本地重新渲染有声样片</strong></summary>

需要 Node.js、npm、Python 3、NumPy，以及可在命令行调用的 FFmpeg 和 ffprobe。FFmpeg 需支持 H.264 编码器 `libx264`、AAC 和 `loudnorm`。以下命令在仓库根目录运行，建议使用独立的 Python 环境。

```bash
npm install --no-save --package-lock=false playwright-core
npx playwright-core install chromium
python -m pip install numpy
node examples/render.cjs huefold-silent.mp4
python examples/score.py huefold-silent.mp4 huefold.mp4
```

渲染脚本先生成静音视频，配乐脚本再合成 `huefold.mp4`。输出文件已存在时脚本会停止，请另选文件名。渲染器默认并行处理 2 段，可用环境变量 `JOBS` 调整并发数（1 到 8）。机器上的字体会影响字形与间距。

本次发布的 MP4 共 **1,080 帧**，画面为 **1920 × 1080、60 fps、BT.709**。音频为 **48 kHz 双声道**，实测综合响度 **−13.9 LUFS**，真峰值 **−1.5 dBTP**。

</details>

---

[MIT 许可](LICENSE) · [Yongchong Lu](https://github.com/chongchonghaoman) · [English](README.en.md)
