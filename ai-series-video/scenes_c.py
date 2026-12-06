import math

from common import *


def waveform(width=6.0, n=60, color=C_TEAL, amp=0.6, seed=1):
    bars = VGroup(*[Rectangle(width=width / n * 0.6, height=max(0.06, amp * abs(math.sin(i * 0.7 + seed) *
                                                                         math.cos(i * 0.23 * seed))),
                              stroke_width=0, fill_color=color, fill_opacity=0.85) for i in range(n)])
    return bars.arrange(RIGHT, buff=width / n * 0.4)


class Voices(VScene):
    def construct(self):
        # Beat 0: Kokoro, measured
        self.beat(0)
        top = strip("voices")
        self.play(FadeIn(top), run_time=0.6)
        head = T("speech models are small and fast", 32, LOCAL).move_to(UP * 2.0)
        self.play(FadeIn(head), run_time=0.6)
        self.cue("The voice")
        wave = waveform().move_to(UP * 0.5)
        name = T("Kokoro  ·  82 million parameters", 26).next_to(wave, DOWN, buff=0.35)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in wave], lag_ratio=0.02), FadeIn(name), run_time=1.4)
        self.cue("It read")
        audio_m = MEASURED["kokoro_audio_s"] / 60
        L = 9.0
        b1 = hbar(audio_m, audio_m, L, C_GREY, height=0.36).move_to(LEFT * 4.5 + DOWN * 1.6, aligned_edge=LEFT)
        b2 = hbar(MEASURED["kokoro_wall_s"] / 60, audio_m, L, LOCAL, height=0.36) \
            .move_to(LEFT * 4.5 + DOWN * 2.4, aligned_edge=LEFT)
        l1 = T(f"narration: {audio_m:.1f} min", 22, C_GREY).next_to(b1, UP, buff=0.08).align_to(b1, LEFT)
        l2 = T(f"time to synthesize on this Mac: {MEASURED['kokoro_wall_s']:.0f} s", 22, LOCAL) \
            .next_to(b2, RIGHT, buff=0.25)
        self.play(GrowFromEdge(b1, LEFT), FadeIn(l1), run_time=0.8)
        self.play(GrowFromEdge(b2, LEFT), FadeIn(l2), run_time=0.6)

        # Beat 1: a cast needs designed voices
        self.beat(1)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        fixed = T("Kokoro: a fixed set of voices, no cloning", 26, C_GREY).move_to(UP * 2.2)
        self.play(FadeIn(fixed), run_time=0.6)
        self.cue("a gravelly")
        cast = VGroup(*[VGroup(stage_box(who, c, w=3.2, h=0.8, size=26), waveform(3.0, 30, c, a, sd).scale(0.8))
                        .arrange(DOWN, buff=0.25)
                        for who, c, a, sd in (("gravelly patriarch", C_BLUE, 0.9, 1.3), ("nervous lawyer", C_PURPLE, 0.5, 2.7))]) \
            .arrange(RIGHT, buff=1.2).move_to(UP * 0.5)
        self.play(FadeIn(cast[0]), run_time=0.5)
        self.cue("a nervous")
        self.play(FadeIn(cast[1]), run_time=0.5)
        self.cue("Open models that clone")
        opts = VGroup(T("local: IndexTTS2 · Qwen3-TTS  (clone from a short sample)", 24, LOCAL),
                      T("cloud: ElevenLabs", 24, CLOUD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(DOWN * 1.9)
        self.play(FadeIn(opts[0]), run_time=0.6)
        self.cue("ElevenLabs")
        self.play(FadeIn(opts[1]), run_time=0.5)

        # Beat 2: lip sync costs what video costs
        self.beat(2)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        top2 = strip("lip sync")
        self.play(Transform(top, top2), run_time=0.5)
        ls = stage_box("lip sync", C_GOLD, w=2.6, h=0.9, size=28).move_to(LEFT * 3.0 + UP * 0.5)
        vm = stage_box("video model", C_RED, w=2.6, h=0.9, size=28).move_to(RIGHT * 3.0 + UP * 0.5)
        self.cue("The open lip-sync")
        name = T("e.g. InfiniteTalk", 22, C_GREY).next_to(ls, DOWN, buff=0.2)
        self.play(FadeIn(ls), FadeIn(name), run_time=0.6)
        self.cue("are built on top")
        arr = Arrow(ls.get_right(), vm.get_left(), buff=0.2, color=C_GREY)
        built = T("built on", 22, C_GREY).next_to(arr, UP, buff=0.1)
        self.play(GrowArrow(arr), FadeIn(built), FadeIn(vm), run_time=0.8)
        self.cue("so they cost")
        same = T("same arithmetic, same cost", 28, C_RED).move_to(DOWN * 1.2)
        self.play(FadeIn(same), run_time=0.5)
        self.cue("little evidence")
        mac = T("on a Mac: unproven", 26, C_GREY).next_to(same, DOWN, buff=0.35)
        self.play(FadeIn(mac), run_time=0.5)

        # Beat 3: cloud, or direct around it
        self.beat(3)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        cloud = card(["Hedra · sync.so", "≈ 8–13¢ per second of footage"], CLOUD, size=26, title="cloud lip sync") \
            .move_to(LEFT * 3.3 + UP * 0.3)
        self.play(FadeIn(cloud), run_time=0.7)
        self.cue("Or you direct")
        # an over-the-shoulder frame: a dark shoulder in front, the listener facing camera
        frame = Rectangle(width=4.4, height=2.6, stroke_color=C_GREY, stroke_width=2).move_to(RIGHT * 3.3 + UP * 0.3)
        shoulder = Ellipse(width=1.8, height=1.6, stroke_width=0, fill_color=C_DIM, fill_opacity=1) \
            .move_to(frame.get_corner(DL) + RIGHT * 1.05 + UP * 0.85)
        face = Circle(radius=0.55, stroke_color=C_PURPLE, stroke_width=3).move_to(frame.get_center() + RIGHT * 0.9 + UP * 0.2)
        body = Arc(radius=0.9, start_angle=PI, angle=-PI, stroke_color=C_PURPLE, stroke_width=3) \
            .next_to(face, DOWN, buff=0.05)
        ots = VGroup(frame, face, body, shoulder)
        cap = T("over the shoulder: the speaker's mouth is off-screen", 20, C_GREY).next_to(frame, DOWN, buff=0.2)
        self.play(Create(frame), FadeIn(VGroup(face, body, shoulder)), run_time=0.9)
        self.play(FadeIn(cap), run_time=0.4)
        self.end()


class Music(VScene):
    def construct(self):
        # Beat 0: theme song
        self.beat(0)
        top = strip("music")
        self.play(FadeIn(top), run_time=0.6)
        head = T("a theme song, with vocals", 32).move_to(UP * 2.0)
        self.play(FadeIn(head), run_time=0.6)
        self.cue("Open music")
        local = card(["writes and sings a full song", "ships a launcher for Apple silicon"], LOCAL, size=24,
                     title="ACE-Step (local)").move_to(LEFT * 3.3 + DOWN * 0.2)
        self.play(FadeIn(local), run_time=0.8)
        self.cue("Suno is")
        cloud = card(["downloads limited by plan", "since its label licensing deals"], CLOUD, size=24,
                     title="Suno (cloud)").move_to(RIGHT * 3.3 + DOWN * 0.2)
        self.play(FadeIn(cloud), run_time=0.8)

        # Beat 1: the edit
        self.beat(1)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not top], run_time=0.5)
        top2 = strip("edit")
        self.play(Transform(top, top2), run_time=0.5)
        tracks = VGroup()
        specs = [("video", C_GOLD, [1.4, 0.9, 1.6, 0.7, 1.2, 1.1, 1.5]), ("dialogue", C_BLUE, [2.0, 1.1, 2.4, 1.6]),
                 ("music", C_PURPLE, [8.2])]
        for i, (name, c, lens) in enumerate(specs):
            clips = VGroup(*[Rectangle(width=w - 0.06, height=0.5, stroke_width=0, fill_color=c, fill_opacity=0.7)
                             for w in lens]).arrange(RIGHT, buff=0.06 if name == "video" else 0.35)
            label = T(name, 22, C_GREY)
            row = VGroup(label, clips).arrange(RIGHT, buff=0.4)
            label.align_to(LEFT * 6.2, LEFT)
            clips.next_to(LEFT * 4.4, RIGHT, buff=0).set_y(0)
            row.move_to(UP * (1.4 - i * 0.8), coor_mask=[0, 1, 0])
            tracks.add(row)
        self.cue("DaVinci")
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in tracks], lag_ratio=0.3), run_time=1.2)
        self.cue("and ffmpeg")
        cmd = M("ffmpeg -i shots.txt -i dialogue.wav -i theme.wav … episode07.mp4", 20, C_YELLOW).move_to(DOWN * 1.6)
        self.play(FadeIn(cmd), run_time=0.6)
        self.cue("which is exactly")
        who = T("an agent writes and runs this", 24, C_PURPLE).next_to(cmd, DOWN, buff=0.35)
        self.play(FadeIn(who), run_time=0.5)

        # Beat 2: trademarks
        self.beat(2)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        warn = card(["plays off real football teams", "“not affiliated with the league”"], C_RED, size=28,
                    title="The Four Families").move_to(UP * 0.6)
        self.play(FadeIn(warn), run_time=0.8)
        self.cue("Your own show")
        own = T("your own show: invent your characters", 30, LOCAL).move_to(DOWN * 1.8)
        self.play(FadeIn(own, shift=UP * 0.2), run_time=0.7)
        self.end()


class Plan(VScene):
    def construct(self):
        # Beat 0: the split
        self.beat(0)
        cols = VGroup(T("on this Mac", 34, LOCAL), T("in the cloud", 34, CLOUD)).arrange(RIGHT, buff=4.0) \
            .move_to(UP * 2.6)
        self.play(FadeIn(cols), run_time=0.6)
        local_items = ["script", "story bible", "key frames", "draft video", "voices", "music", "edit"]
        cloud_items = ["hero shots", "lip sync"]
        lv = VGroup(*[T(s, 28) for s in local_items]).arrange(DOWN, buff=0.2).next_to(cols[0], DOWN, buff=0.4)
        cv = VGroup(*[T(s, 28) for s in cloud_items]).arrange(DOWN, buff=0.2).next_to(cols[1], DOWN, buff=0.4)
        self.cue("On this Mac")
        self.play(LaggedStart(*[FadeIn(i, shift=DOWN * 0.1) for i in lv], lag_ratio=0.35), run_time=2.6)
        self.cue("In the cloud")
        self.play(LaggedStart(*[FadeIn(i, shift=DOWN * 0.1) for i in cv], lag_ratio=0.4), run_time=1.0)

        # Beats 1 and 2: a week
        self.beat(1)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        W = 12.6
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        cols = VGroup(*[Rectangle(width=W / 7, height=4.6, stroke_color=C_DIM, stroke_width=1) for _ in days]) \
            .arrange(RIGHT, buff=0).move_to(DOWN * 0.5)
        heads = VGroup(*[T(d, 24, C_GREY).next_to(cols[i], UP, buff=0.12) for i, d in enumerate(days)])
        self.play(Create(cols), FadeIn(heads), run_time=0.8)
        dw = W / 7

        def block(start, length, row, text, color):
            r = Rectangle(width=dw * length - 0.08, height=0.85, stroke_width=0, fill_color=color, fill_opacity=0.75)
            r.move_to(cols.get_left() + RIGHT * (dw * start + dw * length / 2) + UP * (1.4 - row * 0.95))
            lab = T(text, 18, WHITE)
            if lab.width > r.width - 0.1:
                lab.scale_to_fit_width(r.width - 0.15)
            return VGroup(r, lab.move_to(r))

        plan = [
            ("Monday", 0, 1, 0, "script +\nshot list", LOCAL),
            ("Tuesday, generate", 1, 1, 0, "key frames", LOCAL),
            ("Tuesday night", 1.6, 2.4, 1, "draft video renders overnight", LOCAL),
            ("Friday", 4, 1, 0, "pick takes", C_GREY),
            ("send the hero", 4, 1, 2, "hero shots +\nlip sync", CLOUD),
            ("record the voices", 4, 1, 3, "voices", LOCAL),
            ("The weekend", 5, 2, 0, "the edit", C_PURPLE),
        ]
        for i, (phrase, start, length, row, text, color) in enumerate(plan):
            if phrase == "Friday":
                self.beat(2)
            self.cue(phrase)
            b = block(start, length, row, text, color)
            self.play(GrowFromEdge(b[0], LEFT), FadeIn(b[1]), run_time=0.6)

        # Beat 3: the rule
        self.beat(3)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        r1 = VGroup(T("text and speech", 34, C_TEAL), T("→ limited by memory →", 28, C_GREY),
                    T("this Mac", 34, LOCAL)).arrange(RIGHT, buff=0.4).move_to(UP * 1.0)
        r2 = VGroup(T("video", 34, C_GOLD), T("→ limited by arithmetic →", 28, C_GREY),
                    T("rent help", 34, CLOUD)).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.6)
        self.cue("Text and speech")
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.9)
        self.cue("Video is")
        self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=0.9)
        self.end(tail=2.0)
