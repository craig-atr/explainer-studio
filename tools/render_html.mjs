#!/usr/bin/env node
/**
 * render_html.mjs — FREE local HTML/CSS/JS -> 1920x1080 MP4 render engine.
 *
 * Drives a self-contained HTML scene deterministically: the scene exposes a
 * global `window.seek(t)` that positions every animation at time t (seconds).
 * We step t from 0..duration at fps, screenshot each frame, then encode with
 * ffmpeg. Deterministic (no rAF timing), so renders are reproducible.
 *
 *   node tools/render_html.mjs --html scene.html --out scene.mp4 --duration 8
 *
 * Flags: --fps 30 --width 1920 --height 1080 --transparent (omit bg -> alpha PNGs
 * + .mov/qtrle for overlays) --keep-frames.
 *
 * The scene may set `window.DURATION` (seconds); --duration overrides it.
 */
import { chromium } from "playwright";
import { spawn } from "node:child_process";
import { mkdtemp, rm, mkdir } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve, dirname } from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";
import { existsSync, copyFileSync } from "node:fs";

// Ensure the shared framework (_studio.css/_anim.js) sits next to the scene HTML
// so a scene can `<link>`/`<script>` them relatively. Copies from
// tools/html-framework/ only when absent — never clobbers a project's own copy.
function ensureFramework(sceneDir) {
  const fwDir = join(dirname(fileURLToPath(import.meta.url)), "html-framework");
  for (const f of ["_studio.css", "_anim.js"]) {
    const dest = join(sceneDir, f);
    if (!existsSync(dest) && existsSync(join(fwDir, f))) {
      copyFileSync(join(fwDir, f), dest);
      process.stderr.write(`provisioned ${f} from html-framework\n`);
    }
  }
}

function arg(name, def = undefined) {
  const i = process.argv.indexOf(`--${name}`);
  if (i === -1) return def;
  const v = process.argv[i + 1];
  return v === undefined || v.startsWith("--") ? true : v;
}

const htmlPath = arg("html");
const outPath = arg("out");
if (!htmlPath || !outPath) {
  console.error("usage: render_html.mjs --html FILE --out FILE [--duration S] [--fps 30]");
  process.exit(2);
}
const fps = parseInt(arg("fps", "30"), 10);
const width = parseInt(arg("width", "1920"), 10);
const height = parseInt(arg("height", "1080"), 10);
const transparent = !!arg("transparent", false);
const keepFrames = !!arg("keep-frames", false);

function findFfmpeg() {
  return process.env.FFMPEG || "ffmpeg";
}

async function main() {
  ensureFramework(dirname(resolve(htmlPath)));
  const url = pathToFileURL(resolve(htmlPath)).href;
  const framesDir = await mkdtemp(join(tmpdir(), "htmlrender_"));
  const browser = await chromium.launch({ args: ["--force-color-profile=srgb"] });
  const page = await browser.newPage({
    viewport: { width, height },
    deviceScaleFactor: 1,
  });
  await page.goto(url, { waitUntil: "networkidle" });
  // Wait for fonts + the scene's seek() hook.
  await page.evaluate(async () => {
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
  });
  await page.waitForFunction("typeof window.seek === 'function'", null, { timeout: 5000 });

  let duration = parseFloat(arg("duration", "0"));
  if (!duration) duration = await page.evaluate(() => window.DURATION || 4);
  const totalFrames = Math.max(1, Math.round(duration * fps));

  process.stderr.write(`rendering ${totalFrames} frames @ ${fps}fps (${duration}s) ${width}x${height}\n`);
  for (let i = 0; i < totalFrames; i++) {
    const t = i / fps;
    await page.evaluate((tt) => window.seek(tt), t);
    await page.screenshot({
      path: join(framesDir, `f${String(i).padStart(5, "0")}.png`),
      omitBackground: transparent,
      clip: { x: 0, y: 0, width, height },
    });
  }
  await browser.close();

  await mkdir(dirname(resolve(outPath)), { recursive: true });
  const ff = findFfmpeg();
  const common = ["-y", "-loglevel", "error", "-framerate", String(fps),
    "-i", join(framesDir, "f%05d.png")];
  let args;
  if (transparent) {
    // alpha-preserving intermediate for overlay compositing
    args = [...common, "-c:v", "qtrle", "-s", `${width}x${height}`, resolve(outPath)];
  } else {
    args = [...common, "-s", `${width}x${height}`, "-c:v", "libx264",
      "-pix_fmt", "yuv420p", "-r", String(fps), resolve(outPath)];
  }
  await new Promise((res, rej) => {
    const p = spawn(ff, args, { stdio: ["ignore", "inherit", "inherit"] });
    p.on("close", (code) => (code === 0 ? res() : rej(new Error("ffmpeg exit " + code))));
  });
  if (!keepFrames) await rm(framesDir, { recursive: true, force: true });
  if (!existsSync(resolve(outPath))) throw new Error("output not written");
  process.stderr.write(`ok -> ${outPath}\n`);
}

main().catch((e) => { console.error(e); process.exit(1); });
