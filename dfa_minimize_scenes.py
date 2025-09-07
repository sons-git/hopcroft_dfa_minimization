from manim import *

class TableFillingStepByStep(Scene):
    def construct(self):
        # States
        states = ["A", "B", "C", "D", "E", "F"]

        # Create triangular grid for pairs
        table_entries = {}
        rows = []
        for i in range(1, len(states)):
            row = []
            for j in range(i):
                label = f"{states[i]}-{states[j]}"
                txt = Text(label, font_size=28)
                row.append(txt)
                table_entries[(states[i], states[j])] = txt
            rows.append(VGroup(*row).arrange(RIGHT, buff=0.6))
        table = VGroup(*rows).arrange(DOWN, buff=0.4).to_edge(DOWN)
        
        self.play(FadeIn(table))
        self.wait(1)

        # Step 1: Initial marking (final vs non-final)
        nonfinal = {"A", "B", "F"}
        final = {"C", "D", "E"}
        for (s1, s2), txt in table_entries.items():
            if (s1 in final and s2 in nonfinal) or (s2 in final and s1 in nonfinal):
                cross = Cross(txt, stroke_color=RED, stroke_width=6)
                self.play(Create(cross), run_time=0.5)

        self.wait(2)

        # Step 2: Iterative example: mark (A,F)
        pair_af = table_entries[("F","A")]  # table stores (lower, upper)
        highlight = SurroundingRectangle(pair_af, color=YELLOW)
        self.play(Create(highlight))
        self.play(Transform(highlight, Cross(pair_af, stroke_color=RED)))
        self.wait(1)

        # Then mark (B,F)
        pair_bf = table_entries[("F","B")]
        self.play(Create(Cross(pair_bf, stroke_color=RED)))
        self.wait(2)

        # Step 3: Show unmarked remain
        unmarked = [("B","A"), ("C","D"), ("E","C"), ("E","D")]
        for p in unmarked:
            # normalize to match the storage format (i > j)
            s1, s2 = p
            if states.index(s1) < states.index(s2):
                key = (s2, s1)
            else:
                key = (s1, s2)

            rect = SurroundingRectangle(table_entries[key], color=GREEN, buff=0.1)
            self.play(Create(rect), run_time=0.5)


        # Step 4: Equivalence classes
        eq_classes = [["A","B"], ["C","D","E"], ["F"]]
        colors = [BLUE, ORANGE, PURPLE]
        for cls, col in zip(eq_classes, colors):
            text = Text("{" + ",".join(cls) + "}", font_size=36, color=col)
            self.play(Write(text.next_to(table, UP)))
            self.wait(1)
