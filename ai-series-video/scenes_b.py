import re

from common import *


def short(line, n=62):
    """A shot-list line, trimmed for the screen: '[SHOT 01 | 4s | ... ]' -> 'SHOT 01 · ...'."""
    parts = [p.strip() for p in line.strip("[]").split("|")]
    text = f"{parts[0]} · {parts[-1]}" if len(parts) > 1 else line
    text = re.sub(r"\s+", " ", text)
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


class Script(VScene):
    def construct(self):
        # Beat 0: stage 1
        self.beat(0)
        top = strip("script")
        self.play(FadeIn(top), run_time=0.8)
        head = T("writing", 44, C_YELLOW)
        sub = T("fully local", 30, LOCAL).next_to(head, DOWN, buff=0.25)
        self.play(FadeIn(head, shift=UP * 0.2), FadeIn(sub), run_time=0.8)

        # Beat 1: the measured run
        self.beat(1)
        self.play(FadeOut(VGroup(head, sub)), run_time=0.4)
        prompt = card(["a 60-second cold open: a walrus, an otter and a heron", "at a winter dinner, as a shot list"],
                      C_GREY, size=22, title="prompt").move_to(UP * 2.0)
        self.play(FadeIn(prompt), run_time=0.8)
        self.cue("It thought")
        think = VGroup(*[Square(0.09, stroke_width=0, fill_color=C_PURPLE, fill_opacity=0.7) for _ in range(250)]) \
            .arrange_in_grid(5, 50, buff=0.03).move_to(UP * 0.55)
        think_l = T(f"{MEASURED['llm_reasoning_tokens']:,} thinking tokens", 20, C_PURPLE).next_to(think, DOWN, buff=0.1)
        self.play(LaggedStart(*[FadeIn(s) for s in think], lag_ratio=0.01), FadeIn(think_l), run_time=1.6)
        self.cue("then wrote")
        lines = VGroup(*[M(short(s), 17, WHITE) for s in SHOTS[:5]]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        lines.move_to(DOWN * 1.35)
        more = M(f"… {MEASURED['llm_shots']} shots", 17, C_GREY).next_to(lines, DOWN, buff=0.12).align_to(lines, LEFT)
        self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in lines], lag_ratio=0.3), run_time=1.6)
        self.play(FadeIn(more), run_time=0.3)
        self.cue("A minute and a half")
        stats = T(f"{MEASURED['llm_total_s']:.0f} s  ·  {MEASURED['llm_decode_tps']:.0f} tokens/s  ·  "
                  f"{MEASURED['llm_model']}, on this Mac", 22, C_YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(stats), run_time=0.6)
        self.cue("nothing leaving")
        self.play(Indicate(stats, color=LOCAL), run_time=1.0)

        # Beat 2: story bible
        self.beat(2)
        self.play(*[FadeOut(m) for m in (prompt, think, think_l, lines, more, stats)], run_time=0.5)
        bible = card(["WALRUS: grey whiskers, cracked left tusk,", "  navy cardigan, gravelly voice",
                      "OTTER: sleek dark fur, red scarf", "HERON: grey suit, wire glasses",
                      "DINING ROOM: oak table, candles, snow"], C_BLUE, size=17, title="story bible", mono=True) \
            .to_edge(LEFT, buff=0.4).shift(DOWN * 0.3)
        self.play(FadeIn(bible, shift=RIGHT * 0.2), run_time=0.9)
        self.cue("in the exact words")
        phrase = "grey whiskers, cracked left tusk"
        prompts = VGroup(*[card([f"shot {n:02d}: walrus, {phrase},", f"  {rest}"], C_DIM, size=15, mono=True)
                           for n, rest in ((2, "carving the roast"), (6, "raising a glass"), (11, "low angle, alone"))]) \
            .arrange(DOWN, buff=0.25).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.3)
        arrows = VGroup(*[Arrow(bible.get_right(), p.get_left(), buff=0.15, stroke_width=2, color=C_BLUE)
                          for p in prompts])
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(p)) for a, p in zip(arrows, prompts)],
                              lag_ratio=0.3), run_time=1.5)
        self.cue("Consistency")
        same = T("same words, every prompt", 26, C_YELLOW).to_edge(DOWN, buff=0.5)
        self.play(*[p[0].animate.set_stroke(C_YELLOW) for p in prompts], FadeIn(same), run_time=0.7)

        # Beat 3: the agent turns it into files
        self.beat(3)
        self.play(*[FadeOut(m) for m in (bible, prompts, arrows, same)], run_time=0.5)
        agent = stage_box("Claude Code", C_PURPLE, w=2.8, h=0.9, size=28).move_to(LEFT * 4.2 + UP * 0.4)
        self.play(FadeIn(agent), run_time=0.6)
        self.cue("It turns")
        tree = VGroup(*[M(s, 20, c) for s, c in (
            ("ep07/", C_GREY), ("  sc03/", C_GREY), ("    shot07.prompt.txt", WHITE),
            ("    shot07.keyframe.png", WHITE), ("    shot07.take1.mp4", WHITE), ("    shot07.take2.mp4", WHITE),
            ("  queue_overnight.sh", C_YELLOW), ("  assemble.sh", C_YELLOW))]) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 2.0 + UP * 0.2)
        arrow = Arrow(agent.get_right(), tree.get_left(), buff=0.3, color=C_PURPLE)
        self.play(GrowArrow(arrow), LaggedStart(*[FadeIn(t) for t in tree[:6]], lag_ratio=0.2), run_time=1.8)
        self.cue("and the scripts")
        self.play(FadeIn(tree[6:]), run_time=0.6)
        self.cue("That's how")
        meta = T("this video: narration.py → TTS → Manim scenes → ffmpeg", 22, C_GREY).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(meta), run_time=0.6)
        self.end()


class Characters(VScene):
    def construct(self):
        # Beat 0: key frames first
        self.beat(0)
        top = strip("characters")
        self.play(FadeIn(top), run_time=0.6)
        flow = VGroup(stage_box("shot list", C_GREY, w=2.4), stage_box("key frame", C_BLUE, w=2.4),
                      stage_box("moving shot", C_GOLD, w=2.4)).arrange(RIGHT, buff=1.0).move_to(UP * 0.8)
        arrows = VGroup(*[Arrow(flow[i].get_right(), flow[i + 1].get_left(), buff=0.1, color=C_DIM) for i in range(2)])
        self.play(FadeIn(flow[0]), run_time=0.4)
        self.cue("you make a still")
        self.play(GrowArrow(arrows[0]), FadeIn(flow[1]), run_time=0.6)
        self.play(GrowArrow(arrows[1]), FadeIn(flow[2]), run_time=0.6)
        self.cue("Stills are cheap")
        cost = VGroup(T("seconds", 26, LOCAL).next_to(flow[1], DOWN, buff=0.35),
                      T("minutes to hours", 26, C_RED).next_to(flow[2], DOWN, buff=0.35))
        self.play(FadeIn(cost), run_time=0.6)
        self.cue("get the picture right")
        self.play(Circumscribe(flow[1], color=C_YELLOW), run_time=1.0)

        # Beat 1: models and apps
        self.beat(1)
        self.play(FadeOut(VGroup(flow, arrows, cost)), run_time=0.5)
        models = card(["FLUX.2", "Qwen-Image", "Z-Image-Turbo"], C_BLUE, size=28, title="open image models") \
            .move_to(LEFT * 3.3 + UP * 0.2)
        apps = card(["Draw Things", "MLX tools (mflux)", "ComfyUI"], C_TEAL, size=28, title="on a Mac") \
            .move_to(RIGHT * 3.3 + UP * 0.2)
        self.cue("FLUX")
        self.play(FadeIn(models, shift=RIGHT * 0.2), run_time=0.7)
        self.cue("through apps")
        self.play(FadeIn(apps, shift=LEFT * 0.2), run_time=0.7)
        self.cue("Expect")
        per = T("seconds to tens of seconds per image", 30, LOCAL).move_to(DOWN * 2.3)
        self.play(FadeIn(per), run_time=0.6)
        self.add(note("published reports; not yet timed on this machine"))

        # Beat 2: consistency
        self.beat(2)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        prob = T("same character, every shot", 32).move_to(UP * 2.3)
        self.play(FadeIn(prob), run_time=0.6)
        self.cue("Edit models")
        ref = stage_box("reference", C_BLUE, w=2.0, h=1.6).move_to(LEFT * 4.8 + UP * 0.6)
        edit = stage_box("edit model", C_GREY, w=2.2).move_to(LEFT * 2.0 + UP * 0.6)
        new = stage_box("new scene", C_BLUE, w=2.0, h=1.6).move_to(RIGHT * 0.8 + UP * 0.6)
        a1 = Arrow(ref.get_right(), edit.get_left(), buff=0.1, color=C_DIM)
        a2 = Arrow(edit.get_right(), new.get_left(), buff=0.1, color=C_DIM)
        self.play(FadeIn(ref), GrowArrow(a1), FadeIn(edit), run_time=0.8)
        self.play(GrowArrow(a2), FadeIn(new), run_time=0.6)
        self.cue("train a small")
        pics = VGroup(*[Square(0.28, stroke_width=0, fill_color=C_PURPLE, fill_opacity=0.6) for _ in range(20)]) \
            .arrange_in_grid(4, 5, buff=0.06).move_to(LEFT * 4.8 + DOWN * 2.0)
        lora = stage_box("LoRA", C_PURPLE, w=1.5).move_to(LEFT * 2.0 + DOWN * 2.0)
        a3 = Arrow(pics.get_right(), lora.get_left(), buff=0.1, color=C_DIM)
        self.play(LaggedStart(*[FadeIn(p) for p in pics], lag_ratio=0.05), run_time=1.0)
        self.play(GrowArrow(a3), FadeIn(lora), run_time=0.6)
        self.cue("so the model learns")
        who = T("the model learns who he is", 24, C_PURPLE).next_to(lora, RIGHT, buff=0.5)
        self.play(FadeIn(who), run_time=0.6)

        # Beat 3: licences
        self.beat(3)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        rows = [("FLUX.2 klein 4B", "Apache 2.0: any use", LOCAL),
                ("FLUX.2 dev, klein 9B", "non-commercial only", C_RED),
                ("LTX-2.3 (video)", "community licence: big companies pay", C_GOLD),
                ("HunyuanVideo 1.5", "excludes the EU, UK and South Korea", C_GOLD)]
        table = VGroup(*[VGroup(M(n, 22, WHITE), T(l, 24, c)).arrange(RIGHT, buff=0.5) for n, l, c in rows])
        for r in table:
            r[1].shift(RIGHT * (3.6 - r[0].width))
        table.arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 0.2)
        head = T("read the licences", 32, C_YELLOW).next_to(table, UP, buff=0.6)
        self.play(FadeIn(head), run_time=0.5)
        self.cue("Some of these")
        self.play(FadeIn(table[0]), run_time=0.5)
        self.cue("Others are")
        self.play(LaggedStart(*[FadeIn(r) for r in table[1:]], lag_ratio=0.4), run_time=1.4)
        self.end()


class Shots(VScene):
    def construct(self):
        # Beat 0: image to video
        self.beat(0)
        top = strip("shots")
        top[2][0].set_stroke(C_RED)
        top[2][1].set_color(C_RED)
        self.play(FadeIn(top), run_time=0.6)
        head = T("key frame → moving shot", 36).move_to(UP * 1.6)
        self.play(FadeIn(head), run_time=0.6)
        self.cue("Wan two point two")
        names = VGroup(card(["Wan 2.2"], C_GOLD, size=32), card(["LTX-2.3"], C_GOLD, size=32)) \
            .arrange(RIGHT, buff=1.0).move_to(DOWN * 0.3)
        self.play(FadeIn(names[0]), run_time=0.4)
        self.play(FadeIn(names[1]), run_time=0.4)
        self.cue("both")
        mac = T("both run on a Mac", 28, LOCAL).next_to(names, DOWN, buff=0.5)
        self.play(FadeIn(mac), run_time=0.5)

        # Beat 1: published speeds
        self.beat(1)
        self.play(FadeOut(VGroup(head, names, mac)), run_time=0.4)
        cap = T("seconds of compute per second of video  (published, smaller M5 chips)", 22, C_GREY).move_to(UP * 2.4)
        self.play(FadeIn(cap), run_time=0.5)
        L = 7.5
        data = [("LTX-2.3 · M5 Pro · 704×512", 30), ("Wan 2.2 14B · M5 Max · 512×320", 125)]
        bars = VGroup()
        for i, (name, v) in enumerate(data):
            b = hbar(v, 130, L, C_GOLD).move_to(LEFT * 5.0 + UP * (1.2 - i * 1.3), aligned_edge=LEFT)
            lab = T(name, 22, WHITE).next_to(b, UP, buff=0.1).align_to(b, LEFT)
            val = T(f"≈ {v} s", 24, C_GOLD).next_to(b, RIGHT, buff=0.2)
            bars.add(VGroup(b, lab, val))
        self.cue("put LTX")
        self.play(GrowFromEdge(bars[0][0], LEFT), FadeIn(bars[0][1]), FadeIn(bars[0][2]), run_time=0.8)
        self.cue("Wan's big model")
        self.play(GrowFromEdge(bars[1][0], LEFT), FadeIn(bars[1][1]), FadeIn(bars[1][2]), run_time=1.0)
        self.add(note("modelfit.io guides; LTX at 121 frames, Wan A14B 4-bit at 81 frames"))

        # Beat 2: scale to this machine and to an episode
        self.beat(2)
        warn = T("not yet timed on this machine", 24, C_RED).move_to(DOWN * 1.4)
        self.play(FadeIn(warn), run_time=0.5)
        self.cue("Scale those")
        scaled = [30 * 20 / 64, 125 * 40 / 64]
        self.play(*[bars[i][0].animate.stretch_to_fit_width(L * v / 130).align_to(bars[i][0], LEFT)
                    for i, v in enumerate(scaled)],
                  *[Transform(bars[i][2], T(f"≈ {v:.0f} s", 24, C_GOLD).next_to(
                      bars[i][0].copy().stretch_to_fit_width(L * v / 130).align_to(bars[i][0], LEFT), RIGHT, buff=0.2))
                    for i, v in enumerate(scaled)], run_time=1.2)
        cores = T("× GPU cores: 20 → 64,  40 → 64   (optimistic)", 22, C_GREY).next_to(warn, DOWN, buff=0.3)
        self.play(FadeIn(cores), run_time=0.5)
        self.cue("multiply by")
        mult = T("× 1,980 s of video per episode", 28, C_YELLOW).next_to(cores, DOWN, buff=0.35)
        self.play(FadeIn(mult), run_time=0.6)

        # Beat 3: on a week's calendar
        self.beat(3)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        W = 11.5
        week = VGroup(*[Rectangle(width=W / 7, height=3.4, stroke_color=C_DIM, stroke_width=1) for _ in range(7)]) \
            .arrange(RIGHT, buff=0).move_to(DOWN * 0.4)
        days = VGroup(*[T(d, 20, C_GREY).next_to(week[i], UP, buff=0.1) for i, d in
                        enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])])
        self.play(Create(week), FadeIn(days), run_time=0.8)
        per_h = W / (7 * 24)
        runs = [("LTX ≈ 5 h", 1980 * 30 * 20 / 64 / 3600, LOCAL, "With LTX"),
                ("Wan ≈ 43 h", 1980 * 125 * 40 / 64 / 3600, C_GOLD, "With Wan"),
                ("Wan at 720p ≈ 10 days", 1980 * 125 * 40 / 64 / 3600 * 5.6, C_RED, "And at a full")]
        for i, (label, hours, c, phrase) in enumerate(runs):
            self.cue(phrase)
            w = min(hours * per_h, W + 1.2)
            b = Rectangle(width=w, height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.8)
            b.move_to(week.get_left() + UP * (0.9 - i * 1.0), aligned_edge=LEFT)
            lab = T(label, 22, WHITE if i < 2 else c)
            if b.width > lab.width + 0.4:
                lab.move_to(b)
            else:
                lab.next_to(b, RIGHT, buff=0.2)
            self.play(GrowFromEdge(b, LEFT), run_time=0.6 + 0.6 * i)
            self.play(FadeIn(lab), run_time=0.3)
            if i == 2:
                lab.set_z_index(2)
                self.play(lab.animate.next_to(week, DOWN, buff=0.2).align_to(week, RIGHT), run_time=0.4)
        self.add(note("estimates for one episode: 33 minutes of video, scaled from published runs"))

        # Beat 4: split local and cloud
        self.beat(4)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        local = card(["every shot, drafted", "overnight, free", "pick the takes that work"], LOCAL, size=26,
                     title="on this Mac").move_to(LEFT * 3.5 + DOWN * 0.2)
        self.play(FadeIn(local), run_time=0.8)
        self.cue("Then send")
        cloud = card(["hero shots, close-ups,", "big moments", "Veo · Kling · Seedance"], CLOUD, size=26,
                     title="in the cloud").move_to(RIGHT * 3.5 + DOWN * 0.2)
        arr = Arrow(local.get_right(), cloud.get_left(), buff=0.2, color=C_GREY)
        self.play(GrowArrow(arr), FadeIn(cloud), run_time=0.9)
        self.cue("finishes in minutes")
        mins = T("minutes, on data-center GPUs", 24, CLOUD).next_to(cloud, DOWN, buff=0.3)
        self.play(FadeIn(mins), run_time=0.5)

        # Beat 5: drafts are the storyboard
        self.beat(5)
        carry = T("key frames · prompts · story bible  carry over", 26, C_GREY).move_to(DOWN * 2.6)
        self.play(FadeIn(carry), run_time=0.7)
        self.cue("They're the storyboard")
        sb = T("local drafts = the storyboard", 32, C_YELLOW).move_to(UP * 2.0)
        self.play(FadeIn(sb, scale=1.1), run_time=0.6)
        self.end()
