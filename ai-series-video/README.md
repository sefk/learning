# Making an AI series on a Mac Studio: explainer video

A ~9.5 minute explainer on how to make an AI-generated cinematic web series,
in the spirit of [The Four Families][ff], on a Mac Studio with an M5 Ultra
(30-core CPU, 64-core GPU) and 256 GB of memory. It covers what runs well
locally, what is still better rented in the cloud, and why: text and speech
models are limited by memory, which this machine has plenty of, while image
and video diffusion is limited by arithmetic.

`make-a-show.mp4` (9:26, 1080p60) is narrated by Heart (Kokoro) and built
with the shared tools in [`../kit`][kit]. As with the other videos, it isn't
committed; publish it as a release asset:

```sh
gh release create ai-series-video-v1 ai-series-video/make-a-show.mp4
```

## What it covers

| # | Scene | Idea |
|---|-------|------|
| 0 | `Hook` | The Four Families: weekly 11-minute episodes, AI-generated cinematography. Can this Mac make that? |
| 1 | `Pipeline` | Seven stages; ~160 shots an episode, ~3 takes each: ~500 clips, ~33 minutes of video a week. |
| 2 | `TwoKinds` | LLM decode is memory-bound (a 159 GB model at 57 tokens/s here); diffusion is compute-bound, where the Mac is roughly half an RTX 5090 (estimate). |
| 3 | `Script` | The measured shot-list run; a story bible for consistency; an agent turning shots into files and queues. |
| 4 | `Characters` | Key frames first; image models and Mac apps; reference editing and LoRAs; licences. |
| 5 | `Shots` | Wan 2.2 and LTX-2.3 speeds from published M5 Pro/Max runs, scaled to this machine and to an episode; draft locally, hero shots in the cloud. |
| 6 | `Voices` | Kokoro (measured here); voice cloning models; lip sync costs what video costs, so cloud or direct around it. |
| 7 | `Music` | ACE-Step vs Suno; the edit in Resolve and ffmpeg; trademarks. |
| 8 | `Plan` | Local vs cloud, and a week's schedule. |

## Where the numbers come from

- **Measured on this machine** (2026-12-05), in [`analysis/measured.json`][m]:
  the script-writing run (`analysis/llm_bench.py` against LM Studio with
  Qwen3.8 Flash-Next, 159 GB: 57.4 tokens/s, 99 s for 4,966 thinking tokens
  and a 14-shot list, saved as `analysis/shot-list-qwen3.8.txt`), and Kokoro
  synthesizing the 8.8-minute narration in 24 s.
- **Not measured here:** image and video generation. Auto mode declined to
  install `mflux` (a third-party image generator) during the session, so the
  video timings are published runs on an M5 Pro (LTX-2.3, ~30 s of compute
  per second of video at 704×512) and an M5 Max (Wan 2.2 A14B 4-bit,
  ~125 s/s at 512×320) from [modelfit.io][mf], scaled by GPU core count
  (20 → 64 and 40 → 64), which is optimistic. The 720p figure scales by
  pixel count (×5.6). All are labelled as estimates on screen. Timing them
  locally would be the obvious next revision.
- **Compute comparison:** Apple publishes no FP16 figure. The M5 Max is
  estimated at ~65–70 TFLOPS ([skorppio][sk]); the 64-core M5 Ultra is taken
  as ~105, against ~209 dense for an RTX 5090 ([Puget][pg]) and ~989 dense
  for an H100.
- **Tool landscape** (licences, cloud services, lip-sync prices) is from web
  research on 2026-12-05 and will date quickly.

## Rebuilding

```sh
uv run kit/tts_kokoro.py ai-series-video heart
uv run python -m kit.build ai-series-video heart --render   # ~2.5 min on the M5 Ultra
```

[ff]: https://www.youtube.com/watch?v=2d2H1yahmUc
[kit]: ../kit/
[m]: analysis/measured.json
[mf]: https://modelfit.io/guides/local-video-generation-mac/
[sk]: https://skorppio.com/blog/apple-m5-max-vs-nvidia-ai-deep-dive
[pg]: https://pugetsystems.com/labs/articles/nvidia-geforce-rtx-5090-amp-5080-ai-review
