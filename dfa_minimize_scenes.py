from manim import *


class TableFillingVisualization(Scene):
    def construct(self):
        # Define a demo DFA (customize as needed)
        states = ["A", "B", "C", "D", "E", "F"]
        alphabet = ["0", "1"]
        finals = {"C", "D", "E"}  # accepting states

        # Transition function δ: (state, symbol) -> state
        delta = {
            ("A", "0"): "B", ("A", "1"): "C",
            ("B", "0"): "A", ("B", "1"): "D",
            ("C", "0"): "E", ("C", "1"): "F",
            ("D", "0"): "E", ("D", "1"): "F",
            ("E", "0"): "E", ("E", "1"): "F",
            ("F", "0"): "F", ("F", "1"): "F",
        }

        # Title and legend
        title = Text("Table-Filling DFA Minimization", font_size=40)
        self.play(FadeIn(title))
        self.play(title.animate.to_edge(UP))

        legend_label = Text("Accepting:", font_size=28)
        legend_vals = Text(" ".join(sorted(list(finals))), font_size=28, color=GREEN)
        legend = VGroup(legend_label, legend_vals).arrange(RIGHT, buff=0.3)
        legend.next_to(title, DOWN, buff=0.4).to_edge(LEFT)
        self.play(FadeIn(legend))

        # Build triangular table
        mapping, grid = self._build_triangle_table(states)
        grid.to_edge(LEFT).shift(DOWN * 0.4)
        self.play(FadeIn(grid, shift=UP * 0.2))

        # Step label helper
        step_label = None

        def set_step(text):
            nonlocal step_label
            new_label = Text(text, font_size=32).next_to(title, DOWN)
            if step_label is None:
                self.play(Write(new_label))
            else:
                self.play(Transform(step_label, new_label))
            step_label = new_label

        # Step 1: Initial marking
        set_step("Step 1: Mark final vs non-final pairs")
        self._animate_initial_marking(states, finals, mapping)

        # Step 2: Iterative propagation
        set_step("Step 2: Iteratively mark distinguishable pairs")
        self._animate_table_filling(states, alphabet, finals, delta, mapping)

        # Step 3: Show equivalence classes
        set_step("Step 3: Remaining unmarked pairs = equivalent states")
        classes = self._compute_equivalence_classes(states, alphabet, finals, delta)
        classes_group = self._show_equivalence_classes(classes)
        classes_group.next_to(grid, RIGHT, buff=1.0).align_to(grid, UP)
        self.play(FadeIn(classes_group))
        self.wait(2)

        # Cleanup step label and softly end
        if step_label is not None:
            self.play(FadeOut(step_label))
        self.wait(1)

    # ---------- UI construction helpers ----------
    def _build_triangle_table(self, states):
        n = len(states)
        mapping = {}  # (i,j) with i<j -> cell VGroup

        rows = []
        for i in range(n - 1):
            row_cells = []
            for j in range(i + 1, n):
                label = f"{states[i]}-{states[j]}"
                rect = RoundedRectangle(corner_radius=0.08, width=1.7, height=0.9)
                txt = Text(label, font_size=26)
                cell = VGroup(rect, txt)
                txt.move_to(rect.get_center())
                row_cells.append(cell)
                mapping[(i, j)] = cell
            row_group = VGroup(*row_cells).arrange(RIGHT, buff=0.25, aligned_edge=LEFT)
            rows.append(row_group)

        grid = VGroup(*rows).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        return mapping, grid

    # ---------- Algorithm and animation ----------
    def _animate_initial_marking(self, states, finals, mapping):
        n = len(states)
        creations = []
        for i in range(n):
            for j in range(i + 1, n):
                p, q = states[i], states[j]
                if (p in finals) ^ (q in finals):
                    cross = Cross(mapping[(i, j)][0], stroke_color=RED, stroke_width=6)
                    creations.append(Create(cross))
        if creations:
            self.play(*creations)
            self.wait(0.3)

    def _animate_table_filling(self, states, alphabet, finals, delta, mapping):
        index = {s: i for i, s in enumerate(states)}
        n = len(states)

        def pair(i, j):
            return (i, j) if i < j else (j, i)

        # Current marked set based on what's drawn (recompute like compute)
        marked = set()
        for i in range(n):
            for j in range(i + 1, n):
                p, q = states[i], states[j]
                if (p in finals) ^ (q in finals):
                    marked.add((i, j))

        changed = True
        while changed:
            changed = False
            new_marks = []
            cleanup = []

            for i in range(n):
                for j in range(i + 1, n):
                    if (i, j) in marked:
                        continue
                    p, q = states[i], states[j]
                    trigger_dep = None
                    for a in alphabet:
                        p1 = delta[(p, a)]
                        q1 = delta[(q, a)]
                        ii, jj = index[p1], index[q1]
                        if ii == jj:
                            continue
                        dep = pair(ii, jj)
                        if dep in marked:
                            trigger_dep = dep
                            break
                    if trigger_dep is not None:
                        dep_cell = mapping[trigger_dep]
                        cur_cell = mapping[(i, j)]
                        dep_high = SurroundingRectangle(dep_cell[0], color=YELLOW)
                        cur_high = SurroundingRectangle(cur_cell[0], color=YELLOW)
                        self.play(Create(dep_high), Create(cur_high))
                        cross = Cross(cur_cell[0], stroke_color=RED, stroke_width=6)
                        new_marks.append(Create(cross))
                        cleanup.extend([FadeOut(dep_high), FadeOut(cur_high)])
                        marked.add((i, j))
                        changed = True
            if new_marks:
                self.play(*new_marks)
            if cleanup:
                self.play(*cleanup)

    def _compute_equivalence_classes(self, states, alphabet, finals, delta):
        index = {s: i for i, s in enumerate(states)}
        n = len(states)

        def pair(i, j):
            return (i, j) if i < j else (j, i)

        marked = set()
        # Initial marks
        for i in range(n):
            for j in range(i + 1, n):
                p, q = states[i], states[j]
                if (p in finals) ^ (q in finals):
                    marked.add((i, j))

        # Propagation
        changed = True
        while changed:
            changed = False
            for i in range(n):
                for j in range(i + 1, n):
                    if (i, j) in marked:
                        continue
                    p, q = states[i], states[j]
                    for a in alphabet:
                        ii = index[delta[(p, a)]]
                        jj = index[delta[(q, a)]]
                        if ii == jj:
                            continue
                        if pair(ii, jj) in marked:
                            marked.add((i, j))
                            changed = True
                            break

        # Build classes from unmarked pairs using DSU
        parent = {s: s for s in states}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) not in marked:
                    union(states[i], states[j])

        groups = {}
        for s in states:
            r = find(s)
            groups.setdefault(r, []).append(s)
        return [sorted(v) for v in groups.values()]

    def _show_equivalence_classes(self, classes):
        colors = [BLUE, GREEN, ORANGE, PURPLE, TEAL, GOLD]
        items = []
        for idx, cls in enumerate(classes):
            label = Text("Class:", font_size=28)
            members = Text(", ".join(cls), font_size=28, color=colors[idx % len(colors)])
            row = VGroup(label, members).arrange(RIGHT, buff=0.3)
            items.append(row)
        group = VGroup(*items).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box = SurroundingRectangle(group, color=WHITE, buff=0.3)
        return VGroup(group, box)
