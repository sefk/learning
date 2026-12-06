from common import *


class Hook(VScene):
    def construct(self):
        # Beat 0: the show
        self.beat(0)
        title = T("The Four Families", 64).move_to(UP * 2.4)
        sub = T("an independent web series  ·  a new 11-minute episode every week", 26, C_GREY) \
            .next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(sub), run_time=0.8)
        self.cue("The families")
        names = ["Bears", "Lions", "Packers", "Vikings"]
        colors = [C_BLUE, C_TEAL, C_GREEN, C_PURPLE]
        fams = VGroup(*[stage_box(n, c, w=2.6, h=1.0, size=30) for n, c in zip(names, colors)]) \
            .arrange(RIGHT, buff=0.35).move_to(DOWN * 0.3)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in fams], lag_ratio=0.25), run_time=1.6)
        self.cue("a bear in")
        bear = T("pinstripe suit", 24, C_BLUE).next_to(fams[0], DOWN, buff=0.3)
        self.play(FadeIn(bear), run_time=0.5)
        self.cue("a lion in")
        lion = T("overalls", 24, C_TEAL).next_to(fams[1], DOWN, buff=0.3)
        self.play(FadeIn(lion), run_time=0.5)
        self.cue("sitting")
        dinner = T("Week 12: Thanksgiving dinner", 28, C_GOLD).move_to(DOWN * 2.6)
        self.play(FadeIn(dinner, shift=UP * 0.2), run_time=0.7)

        # Beat 1: what's in an episode, and how it's made
        self.beat(1)
        self.play(FadeOut(VGroup(fams, bear, lion, dinner)), run_time=0.6)
        feats = VGroup(*[VGroup(Dot(color=c, radius=0.09), T(s, 30)).arrange(RIGHT, buff=0.3)
                         for s, c in (("dialogue", C_BLUE), ("a theme song", C_PURPLE),
                                      ("slow push-ins by candlelight", C_GOLD))]) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 0.1)
        for phrase, f in zip(["dialogue", "a theme song", "slow push-ins"], feats):
            self.cue(phrase)
            self.play(FadeIn(f, shift=RIGHT * 0.2), run_time=0.5)
        self.cue("And the description")
        quote = card(["“original storytelling, fictional characters,", "  and AI-generated cinematography”"],
                     C_GREY, size=26).move_to(DOWN * 2.3)
        self.play(FadeIn(quote), run_time=0.8)
        self.play(Indicate(quote[1][1], color=C_YELLOW, scale_factor=1.05), run_time=1.2)

        # Beat 2: this machine
        self.beat(2)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        q = T("Could you make something like that on your desk?", 36).move_to(UP * 2.2)
        self.play(FadeIn(q), run_time=0.8)
        self.cue("This one is")
        mac = card(["M5 Ultra", "30-core CPU  ·  64-core GPU", "256 GB unified memory"], C_TEAL,
                   title="Mac Studio", size=30).move_to(DOWN * 0.6)
        self.play(FadeIn(mac, shift=UP * 0.2), run_time=1.0)
        self.cue("That's a lot")
        self.play(Indicate(mac[1][3], color=C_YELLOW), run_time=1.0)

        # Beat 3: almost all of it
        self.beat(3)
        self.play(FadeOut(mac), q.animate.move_to(UP * 2.6).set_color(C_GREY), run_time=0.6)
        row = strip(scale=1.0).move_to(UP * 0.4)
        self.play(LaggedStart(*[FadeIn(b) for b in row], lag_ratio=0.1), run_time=1.0)
        self.play(*[b[0].animate.set_stroke(LOCAL).set_fill(LOCAL, 0.12) for i, b in enumerate(row) if i != 2],
                  *[b[1].animate.set_color(LOCAL) for i, b in enumerate(row) if i != 2], run_time=0.8)
        yes = T("almost all of it: yes", 34, LOCAL).move_to(DOWN * 1.9)
        self.play(FadeIn(yes), run_time=0.5)
        self.cue("One stage")
        self.play(row[2][0].animate.set_stroke(C_RED).set_fill(C_RED, 0.15), row[2][1].animate.set_color(C_RED),
                  run_time=0.6)
        ex = T("one exception", 30, C_RED).next_to(row[2], DOWN, buff=0.35)
        self.play(FadeIn(ex), run_time=0.5)
        self.end()


class Pipeline(VScene):
    def construct(self):
        # Beat 0: seven stages
        self.beat(0)
        head = T("what an episode is made of", 30, C_GREY).to_edge(UP, buff=0.6)
        self.play(FadeIn(head), run_time=0.6)
        row = VGroup(*[stage_box(s, C_BLUE, w=1.65) for s in STAGES]).arrange(RIGHT, buff=0.22).move_to(UP * 0.6)
        arrows = VGroup(*[Arrow(row[i].get_right(), row[i + 1].get_left(), buff=0.02, stroke_width=2,
                                max_tip_length_to_length_ratio=0.5, color=C_DIM) for i in range(6)])
        subs = ["", "+ key frames", "as video", "dialogue", "mouths match", "", "puts it together"]
        sublabels = VGroup(*[T(s, 18, C_GREY).next_to(b, DOWN, buff=0.2) for s, b in zip(subs, row)])
        for i, phrase in enumerate(["A script", "Characters", "The shots", "Voices", "Lip sync", "Music",
                                    "And an edit"]):
            self.cue(phrase)
            extra = [GrowArrow(arrows[i - 1])] if i else []
            self.play(FadeIn(row[i], shift=UP * 0.15), FadeIn(sublabels[i]), *extra, run_time=0.45)

        # Beat 1: count the shots
        self.beat(1)
        self.play(FadeOut(VGroup(head, arrows, sublabels)), row.animate.scale(0.62).to_edge(UP, buff=0.35),
                  run_time=0.7)
        eq = VGroup(T("11 min", 40), T("=", 40, C_GREY), T("660 s", 40, C_YELLOW)).arrange(RIGHT, buff=0.3) \
            .move_to(UP * 1.5)
        self.play(FadeIn(eq), run_time=0.7)
        self.cue("Cinematic")
        per = T("÷ about 4 s per shot", 32, C_GREY).next_to(eq, DOWN, buff=0.35)
        self.play(FadeIn(per), run_time=0.6)
        self.cue("so an episode")
        grid = VGroup(*[Square(0.2, stroke_width=0, fill_color=C_BLUE, fill_opacity=0.8) for _ in range(160)]) \
            .arrange_in_grid(5, 32, buff=0.06).move_to(DOWN * 1.4)
        shots = T("≈ 160 shots", 32, C_BLUE).next_to(grid, DOWN, buff=0.3)
        self.play(LaggedStart(*[FadeIn(s) for s in grid], lag_ratio=0.02), run_time=1.8)
        self.play(FadeIn(shots), run_time=0.5)

        # Beat 2: three takes per shot
        self.beat(2)
        self.play(FadeOut(VGroup(eq, per)), run_time=0.5)
        bad = VGroup(T("a paw grows a sixth finger", 26, C_RED), T("a face drifts off-model", 26, C_RED)) \
            .arrange(DOWN, buff=0.2).move_to(UP * 1.4)
        self.cue("a paw")
        self.play(FadeIn(bad[0]), run_time=0.5)
        self.cue("a face")
        self.play(FadeIn(bad[1]), run_time=0.5)
        self.cue("Say you")
        takes = VGroup(*[Square(0.13, stroke_width=0, fill_color=C_DIM, fill_opacity=0.9) for _ in range(480)]) \
            .arrange_in_grid(10, 48, buff=0.04).move_to(DOWN * 1.2)
        for i in range(0, 480, 3):
            takes[i + (i // 3) % 3].set_fill(C_BLUE, 0.9)
        self.play(ReplacementTransform(grid, takes), FadeOut(shots), FadeOut(bad), run_time=1.4)
        three = T("3 takes per shot kept", 30, C_GREY).next_to(takes, DOWN, buff=0.3)
        self.play(FadeIn(three), run_time=0.5)

        # Beat 3: the weekly number
        self.beat(3)
        big = VGroup(T("≈ 500 clips", 48, C_YELLOW), T("≈ 33 minutes of generated video", 36, C_YELLOW),
                     T("every week", 30, C_GREY)).arrange(DOWN, buff=0.25).move_to(UP * 1.3)
        self.play(FadeOut(three), takes.animate.set_opacity(0.35), run_time=0.5)
        self.play(FadeIn(big[0], scale=1.1), run_time=0.6)
        self.play(FadeIn(big[1]), FadeIn(big[2]), run_time=0.7)
        self.cue("It's what decides")
        self.play(Circumscribe(big[1], color=C_YELLOW), run_time=1.2)
        self.end()


class TwoKinds(VScene):
    def construct(self):
        # Beat 0: two columns
        self.beat(0)
        left = T("text and speech", 34, C_TEAL).move_to(LEFT * 3.6 + UP * 3.0)
        right = T("images and video", 34, C_GOLD).move_to(RIGHT * 3.6 + UP * 3.0)
        div = DashedLine(UP * 3.4, DOWN * 3.4, color=C_DIM)
        self.play(FadeIn(left), FadeIn(right), Create(div), run_time=1.0)

        # Beat 1: language models are memory-bound
        self.beat(1)
        mem = RoundedRectangle(width=2.4, height=2.6, corner_radius=0.15, stroke_color=C_TEAL, stroke_width=2) \
            .move_to(LEFT * 5.0 + UP * 0.6)
        wts = VGroup(*[Square(0.16, stroke_width=0, fill_color=C_TEAL, fill_opacity=0.4)
                       for _ in range(80)]).arrange_in_grid(10, 8, buff=0.05).move_to(mem)
        mem_l = T("weights", 20, C_GREY).next_to(mem, DOWN, buff=0.12)
        gpu = RoundedRectangle(width=1.6, height=1.2, corner_radius=0.15, stroke_color=C_GREEN, stroke_width=2) \
            .move_to(LEFT * 2.0 + UP * 0.6)
        gpu_l = T("GPU", 26, C_GREEN).move_to(gpu)
        self.play(Create(mem), FadeIn(wts), FadeIn(mem_l), Create(gpu), FadeIn(gpu_l), run_time=1.0)
        self.cue("For each token")
        toks = VGroup()
        for k in range(3):
            moving = wts.copy().set_fill(C_YELLOW, 0.8)
            self.play(moving.animate.scale(0.2).move_to(gpu), run_time=0.7, rate_func=rush_into)
            tok = Square(0.24, stroke_width=0, fill_color=C_YELLOW, fill_opacity=0.9)
            tok.move_to(LEFT * 5.6 + DOWN * 1.5 + RIGHT * 0.34 * k)
            self.play(FadeOut(moving), FadeIn(tok), run_time=0.3)
            toks.add(tok)
        self.cue("So its speed")
        rule = T("limited by memory", 28, C_TEAL).move_to(LEFT * 3.6 + DOWN * 2.4)
        self.play(FadeIn(rule), run_time=0.6)

        # Beat 2: 256 GB
        self.beat(2)
        self.play(FadeOut(VGroup(mem, wts, mem_l, gpu, gpu_l, toks)), run_time=0.5)
        L = 5.6
        rows = [("RTX 5090", 32, C_GREY), ("this Mac", 256, C_TEAL)]
        bars = VGroup()
        for i, (name, gb, c) in enumerate(rows):
            y = 1.5 - i * 0.9
            b = hbar(gb, 256, L, c, op=0.3 if name == "this Mac" else 0.8).move_to(LEFT * 6.6 + UP * y, aligned_edge=LEFT)
            lab = T(f"{name}  {gb} GB", 22, c).next_to(b, UP, buff=0.08).align_to(b, LEFT)
            bars.add(VGroup(b, lab))
        cap = T("memory a model can live in", 22, C_GREY).move_to(LEFT * 3.6 + UP * 2.4)
        self.play(FadeIn(cap), *[GrowFromEdge(b[0], LEFT) for b in bars], *[FadeIn(b[1]) for b in bars], run_time=1.0)
        self.cue("I ran a model")
        model = hbar(MEASURED["llm_size_gb"], 256, L, C_YELLOW, height=0.42).move_to(bars[1][0], aligned_edge=LEFT)
        ml = T(f"{MEASURED['llm_model']}: {MEASURED['llm_size_gb']} GB", 22, C_YELLOW) \
            .next_to(model, DOWN, buff=0.12).align_to(model, LEFT)
        self.play(GrowFromEdge(model, LEFT), FadeIn(ml), run_time=1.0)
        self.cue("more than any")
        self.play(Indicate(bars[0], color=C_RED), run_time=1.0)
        self.cue("and it wrote")
        tps = T(f"{MEASURED['llm_decode_tps']:.0f} tokens/s, measured", 30, C_YELLOW).move_to(LEFT * 3.6 + DOWN * 1.2)
        self.play(FadeIn(tps, scale=1.1), run_time=0.6)

        # Beat 3: diffusion is compute-bound
        self.beat(3)
        frames = VGroup()
        for k in range(4):
            f = VGroup(*[Square(0.2, stroke_width=0, fill_color=C_GOLD, fill_opacity=0.15 + 0.6 * ((i * 7 + k * 3) % 5) / 5)
                         for i in range(48)]).arrange_in_grid(6, 8, buff=0.03)
            frames.add(f)
        frames.arrange(RIGHT, buff=0.15).scale(0.8).move_to(RIGHT * 3.6 + UP * 1.2)
        noise_l = T("noise → picture, over many steps", 22, C_GREY).next_to(frames, DOWN, buff=0.25)
        self.play(FadeIn(frames), FadeIn(noise_l), run_time=0.8)
        self.cue("Each step")
        for _ in range(3):
            self.play(*[sq.animate.set_fill(C_GOLD, 0.25 + 0.6 * ((hash((id(sq), _)) % 5) / 5)) for f in frames for sq in f],
                      run_time=0.45)
        self.cue("Every weight")
        use = T("each weight used thousands of times per read", 22, C_GREY).next_to(noise_l, DOWN, buff=0.3)
        self.play(FadeIn(use), run_time=0.6)
        self.cue("Now the limit")
        rule2 = T("limited by arithmetic", 28, C_GOLD).move_to(RIGHT * 3.6 + DOWN * 2.4)
        self.play(FadeIn(rule2), *[sq.animate.set_fill(C_GOLD, 0.85) for f in frames for sq in f], run_time=0.8)

        # Beat 4: compute comparison
        self.beat(4)
        self.play(FadeOut(VGroup(frames, noise_l, use)), run_time=0.5)
        L2 = 5.4
        comp = [("this Mac (est.)", 105, C_GOLD), ("RTX 5090", 209, C_GREY), ("H100", 989, C_GREY)]
        cbars = VGroup()
        for i, (name, tf, c) in enumerate(comp):
            y = 1.6 - i * 0.9
            b = hbar(tf, 989, L2, c).move_to(RIGHT * 1.0 + UP * y, aligned_edge=LEFT)
            lab = T(f"{name}  ≈ {tf}", 22, c).next_to(b, UP, buff=0.08).align_to(b, LEFT)
            cbars.add(VGroup(b, lab))
        ccap = T("dense FP16 matrix math, trillions of operations/s", 20, C_GREY).move_to(RIGHT * 3.6 + UP * 2.45)
        self.play(FadeIn(ccap), run_time=0.5)
        self.cue("Apple doesn't")
        self.play(GrowFromEdge(cbars[0][0], LEFT), FadeIn(cbars[0][1]), run_time=0.7)
        self.cue("roughly half")
        self.play(GrowFromEdge(cbars[1][0], LEFT), FadeIn(cbars[1][1]), run_time=0.7)
        self.cue("around a tenth")
        self.play(GrowFromEdge(cbars[2][0], LEFT), FadeIn(cbars[2][1]), run_time=0.9)
        src = T("the Mac figure is an estimate: Apple publishes none", 16, C_GREY) \
            .move_to(RIGHT * 3.6 + DOWN * 3.3)
        self.play(FadeIn(src), run_time=0.4)
        self.cue("Memory is")
        self.play(Indicate(rule, color=C_TEAL), run_time=0.9)
        self.cue("Arithmetic is")
        self.play(Indicate(rule2, color=C_GOLD), run_time=0.9)
        self.end()
