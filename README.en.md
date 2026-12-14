<p align="center">
  <img src="docs/media/cover.webp" width="100%" alt="Product Launch Film · Agent Skill · 18 seconds · 1920 × 1080 · 60 FPS">
</p>

<h1 align="center">Turn one feature into an 18-second film</h1>

<p align="center">
  Give your agent a screen recording, a sequence of screenshots, or a working app.<br>
  Pick one interaction and follow it from the first input to the finished work.
</p>

<p align="center">
  <a href="#get-started"><strong>Get started</strong></a> ·
  <a href="https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/huefold-1080p60.mp4">Film with sound ↗</a> ·
  <a href="SKILL.md">SKILL.md</a> ·
  <a href="README.md">简体中文</a>
</p>

<p align="center">
  <a href="https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/huefold-1080p60.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="docs/media/still.webp">
      <img src="docs/media/huefold.webp" width="100%" alt="Huefold pulls five colors from a sunset. The palette travels from the phone onto a record sleeve, a magazine and a café poster.">
    </picture>
  </a>
  <br>
  <sub>Huefold · Original concept film · Silent loop · <a href="examples/huefold.html">Scene source</a></sub>
</p>

**What can you make from a sunset?** Huefold is a fictional color picker. The film shows one tap on “Copy palette,” then stays with the colors for three more seconds. The same blue, coral and pale yellow turn up on a record sleeve, a travel magazine and a café poster.

## Get started

Run this in your project directory and select your agent when prompted.

```bash
npx skills add chongchonghaoman/product-launch-film
```

For manual installation, download the [small skill package](https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/product-launch-film.zip) and put the extracted `product-launch-film` folder in your agent’s skills directory. To try it once, attach [SKILL.md](SKILL.md) alongside your material. The production notes are in Chinese. You can specify the language of the film in your prompt.

### Try it with your product

> Use `$product-launch-film` to make an 18-second landscape film for the homepage of my notes app.<br>
> In `./demo/` you’ll find a recording, three high-resolution screens and the logo.<br>
> Show how a reader turns a paragraph into a flashcard, flips it, and jumps back to the exact line that supports the answer.<br>
> Follow the same paragraph throughout. Keep the whole phone in view for the tap. End with the answer and the source sentence side by side.<br>
> Use short English titles and no voice-over. Deliver an MP4 with sound at 1080p60, a contact sheet and an editable project.

**The skill gives your agent a production guide.** The shot list, animation cues, sound design and review steps live in one Markdown file. An agent that can read files can plan the film. To export an MP4, it also needs access to a code runner, a browser renderer and FFmpeg.

## Why the phone stays on screen at 10.42 seconds

If the phone and all the text leave together, the viewer sees a flash of empty background. Let the words and swatches clear first. Keep the phone opaque while the dark circle expands over it, then hide the underlying scene once the circle reaches every corner.

<p align="center">
  <img src="docs/media/iris.webp" width="100%" alt="At 10.42 seconds the phone is still visible. At 10.67 the iris covers most of it. The dark scene fills the frame at 10.97.">
</p>

The transition marks a change of subject, from how the feature works to what someone can make with it.

| Time | In Huefold | For your film |
| :--- | :--- | :--- |
| `00.00–02.26` | “Keep the sunset.” | Open with something the viewer wants to do. |
| `02.26–05.73` | Five swatches emerge from the illustration. | Show the input and the first result in one shot. |
| `05.73–10.42` | The phone turns. A tap sends the colors off the screen. | Hold on the action until the interface responds. |
| `10.42–15.17` | The iris opens onto three finished designs. | Show the result in use. Carry a recognizable detail across the cut. |
| `15.17–18.00` | “One sky. Many lives.” The wordmark settles. | Let the audience finish reading before you reveal the mark. |

## Take the film apart

Download the [standalone HTML scene](https://github.com/chongchonghaoman/product-launch-film/releases/download/v1.0.0/huefold.html) and open it in a browser. Click to pause, then drag the playhead. This silent version contains the vector art, concept interface and animation in one file.

| To change | Start here |
| --- | --- |
| Colors, illustration and titles | The `colors` array, `#coast` and title elements in [huefold.html](examples/huefold.html) |
| Camera, transitions and timing | `window.seek(t)` in the same file sets the entire scene at time `t` in seconds |
| Frame capture and encoding | [render.cjs](examples/render.cjs) renders eight segments against a single frame clock at 60 fps |
| Score and sound cues | [score.py](examples/score.py) synthesizes the 124 BPM stereo track and places effects at specific times |

<details>
<summary><strong>Render the film with sound locally</strong></summary>

Use Node.js, npm, Python 3, NumPy, FFmpeg and ffprobe. FFmpeg needs `libx264`, AAC and the `loudnorm` filter. Run these commands from the repository root, preferably with a Python virtual environment active.

```bash
npm install --no-save --package-lock=false playwright-core
npx playwright-core install chromium
python -m pip install numpy
node examples/render.cjs huefold-silent.mp4
python examples/score.py huefold-silent.mp4 huefold.mp4
```

The renderer writes a silent MP4. The second script creates the score and muxes it into `huefold.mp4`. Both refuse to overwrite existing output. The renderer processes two segments at a time by default. Set `JOBS` to a value from 1 to 8 to tune concurrency. Installed fonts can affect type metrics.

The published film contains **1,080 frames** at **1920 × 1080, 60 fps, BT.709**. Its **48 kHz stereo** track measures **−13.9 LUFS** integrated and **−1.5 dBTP** true peak.

</details>

---

[MIT license](LICENSE) · [Yongchong Lu](https://github.com/chongchonghaoman) · [简体中文](README.md)
