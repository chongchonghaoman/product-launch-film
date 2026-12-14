// Export the silent reference scene at exactly 60 fps. This also works without the soundtrack.
const { chromium } = require('playwright-core');
const { resolve, join, dirname } = require('node:path');
const { pathToFileURL } = require('node:url');
const { mkdtemp, open, rm, rmdir } = require('node:fs/promises');
const { execFileSync } = require('node:child_process');

const fps = 60, frames = 18 * fps, segments = 8;
const parallel = Math.max(1, Math.min(8, parseInt(process.env.JOBS, 10) || 2));
const output = resolve(process.argv[2] || 'huefold-silent.mp4');
const entry = pathToFileURL(join(__dirname, 'huefold.html')).href + '?render';

async function render() {
  execFileSync('ffmpeg', ['-version'], {stdio:'ignore'});
  const scratch = await mkdtemp(join(dirname(output), '.huefold-'));
  let browser;
  try {
    browser = await chromium.launch({
      headless:true, chromiumSandbox:true, args:['--force-color-profile=srgb']
    });
    let next = 0;
    async function worker() {
      const page = await browser.newPage({ viewport:{width:1920,height:1080}, deviceScaleFactor:1 });
      try {
        await page.goto(entry);
        await page.evaluate(() => document.fonts.ready);
        while (next < segments) {
          const n = next++;
          const from = n*frames/segments, until = (n+1)*frames/segments;
          const file = await open(join(scratch,n+'.mjpeg'),'wx');
          try {
            for (let i=from; i<until; ++i) {
              await page.evaluate(t => window.seek(t),i/fps);
              const jpeg = await page.screenshot({type:'jpeg',quality:97});
              await file.writeFile(jpeg);
            }
          } finally { await file.close() }
          console.log('Rendered frames %d–%d',from,until-1);
        }
      } finally { await page.close() }
    }
    const tasks = await Promise.allSettled(Array.from({length:parallel},worker));
    const failed = tasks.find(job=>job.status==='rejected');
    if (failed) throw failed.reason;
    await browser.close();
    browser = null;
    // Binary concatenation of ordered MJPEG streams, with one input time base.
    const parts = Array.from({length:segments},(_,i)=>i+'.mjpeg').join('|');
    execFileSync('ffmpeg',[
      '-hide_banner','-loglevel','error','-n','-f','image2pipe','-framerate',String(fps),
      '-c:v','mjpeg','-i','concat:'+parts,
      '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos,format=yuv420p',
      '-c:v','libx264','-profile:v','high','-preset','medium','-crf','16',
      '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv',
      '-movflags','+faststart',output
    ],{cwd:scratch,stdio:'inherit'});
    const result = JSON.parse(execFileSync('ffprobe',[
      '-v','error','-show_entries','stream=nb_frames,r_frame_rate','-of','json',output
    ]));
    if (+result.streams[0].nb_frames !== frames || result.streams[0].r_frame_rate !== '60/1')
      throw new Error('Unexpected frame count or rate');
    console.log('Saved',output);
  } finally {
    if (browser) await browser.close();
    for (let i=0; i<segments; ++i) await rm(join(scratch,i+'.mjpeg'),{force:true});
    await rmdir(scratch);
  }
}
render().catch(error=>{console.error(error);process.exitCode=1});
