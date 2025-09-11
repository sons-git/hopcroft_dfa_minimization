from manim import *


class TableFillingVisualization(Scene):
    def construct(self):
        # DFA from tutorial - exactly as specified
        states = ["A", "B", "C", "D", "E", "F"]
        alphabet = ["0", "1"]
        finals = {"C", "D", "E"}  # accepting states
        non_finals = {"A", "B", "F"}  # non-accepting states

        # Transition function δ: (state, symbol) -> state
        delta = {
            ("A", "0"): "B", ("A", "1"): "C",
            ("B", "0"): "A", ("B", "1"): "D",
            ("C", "0"): "E", ("C", "1"): "F",
            ("D", "0"): "E", ("D", "1"): "F",
            ("E", "0"): "E", ("E", "1"): "F",
            ("F", "0"): "F", ("F", "1"): "F",
        }

        # Introduction screen
        self._show_introduction(states, alphabet, finals, non_finals)
        
        # Build the table
        mapping, grid = self._build_triangle_table(states)
        self._show_table(grid)
        
        # Step 1: Initial marking based on final/non-final status
        self._step_1_initial_marking(states, finals, mapping, grid)
        
        # Step 2: Iterative marking
        self._step_2_iterative_marking(states, alphabet, delta, mapping, grid)
        
        # Step 3: Show final equivalence classes  
        self._step_3_equivalence_classes(states, alphabet, finals, delta, grid)
        
        # Final summary
        self._show_summary()

    def _show_introduction(self, states, alphabet, finals, non_finals):
        """Introduction scene explaining the DFA and algorithm goal"""
        title = Text("Table-Filling Algorithm for DFA Minimization", font_size=36)
        title.to_edge(UP)
        
        # DFA description
        dfa_info = VGroup(
            Text("DFA Example:", font_size=28, weight=BOLD),
            Text(f"States: {{{', '.join(states)}}}", font_size=24),
            Text(f"Alphabet: {{{', '.join(alphabet)}}}", font_size=24),
            Text(f"Accepting States: {{{', '.join(sorted(finals))}}}", font_size=24, color=GREEN),
            Text(f"Non-Accepting States: {{{', '.join(sorted(non_finals))}}}", font_size=24, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        # Algorithm explanation
        algo_desc = VGroup(
            Text("Goal: Find equivalent states by elimination", font_size=26, weight=BOLD),
            Text("• Two states are distinguishable if we can find a string", font_size=22),
            Text("  that leads one to accept and the other to reject", font_size=22),
            Text("• We mark distinguishable pairs with 'X'", font_size=22),
            Text("• Unmarked pairs represent equivalent states", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        
        content = VGroup(dfa_info, algo_desc).arrange(DOWN, buff=0.8)
        content.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title))
        self.wait(1)
        self.play(FadeIn(dfa_info, shift=UP*0.3))
        self.wait(2)
        self.play(FadeIn(algo_desc, shift=UP*0.3))
        self.wait(3)
        
        # Clear for next scene
        self.play(FadeOut(content), FadeOut(title))

    def _show_table(self, grid):
        """Display the triangular table"""
        title = Text("Step 1: Create Table of All State Pairs", font_size=32)
        title.to_edge(UP)
        
        explanation = Text("Lower triangular table shows all unique pairs of states", font_size=24)
        explanation.next_to(title, DOWN, buff=0.3)
        
        # Position table
        grid.scale(0.9).center().shift(DOWN*0.5)
        
        self.play(Write(title))
        self.play(Write(explanation))
        self.wait(1)
        self.play(FadeIn(grid, shift=UP*0.2))
        self.wait(2)
        
        # Clear explanatory text, keep title and table
        self.play(FadeOut(explanation))

    def _step_1_initial_marking(self, states, finals, mapping, grid):
        """Step 1: Mark all pairs with different final/non-final status"""
        step_title = Text("Step 1: Mark Final vs Non-Final Pairs", font_size=32)
        step_title.to_edge(UP)
        
        explanation = VGroup(
            Text("Rule: States with different acceptance status are", font_size=24),
            Text("immediately distinguishable → Mark with 'X'", font_size=24, color=RED)
        ).arrange(DOWN, aligned_edge=LEFT)
        explanation.next_to(step_title, DOWN, buff=0.3).to_edge(LEFT)
        
        self.play(Transform(self.mobjects[0], step_title))  # Replace existing title
        self.play(FadeIn(explanation))
        self.wait(1)
        
        # Mark pairs systematically
        n = len(states)
        marks_to_create = []
        pairs_marked = []
        
        for i in range(n):
            for j in range(i + 1, n):
                p, q = states[i], states[j]
                if (p in finals) != (q in finals):  # Different final status
                    cell = mapping[(i, j)]
                    cross = Cross(cell[0], stroke_color=RED, stroke_width=6)
                    marks_to_create.append(cross)
                    pairs_marked.append(f"({p},{q})")
        
        # Show which pairs will be marked
        pairs_text = Text(f"Marking pairs: {', '.join(pairs_marked)}", font_size=20)
        pairs_text.next_to(explanation, DOWN, buff=0.5).to_edge(LEFT)
        
        self.play(Write(pairs_text))
        self.wait(1)
        
        # Create all marks at once for this step
        if marks_to_create:
            self.play(*[Create(mark) for mark in marks_to_create])
            self.wait(1)
        
        # Update explanation
        result_text = Text(f"Marked {len(marks_to_create)} pairs as distinguishable", 
                          font_size=24, color=GREEN)
        result_text.next_to(pairs_text, DOWN, buff=0.3).to_edge(LEFT)
        
        self.play(Write(result_text))
        self.wait(2)
        
        # Clear explanatory text for next step
        self.play(FadeOut(explanation), FadeOut(pairs_text), FadeOut(result_text))

    def _step_2_iterative_marking(self, states, alphabet, delta, mapping, grid):
        """Step 2: Iteratively mark pairs whose transitions lead to marked pairs"""
        step_title = Text("Step 2: Iterative Marking", font_size=32)
        step_title.to_edge(UP)
        
        explanation = VGroup(
            Text("For each unmarked pair (p,q), check if ∃symbol a such that:", font_size=22),
            Text("δ(p,a) and δ(q,a) form an already marked pair", font_size=22),
            Text("If yes → mark (p,q) as distinguishable", font_size=22, color=RED)
        ).arrange(DOWN, aligned_edge=LEFT)
        explanation.next_to(step_title, DOWN, buff=0.3).to_edge(LEFT)
        
        self.play(Transform(self.mobjects[0], step_title))
        self.play(FadeIn(explanation))
        self.wait(2)
        
        # Get current marked pairs (from step 1)
        marked = self._get_marked_pairs(states, {"C", "D", "E"})
        index = {s: i for i, s in enumerate(states)}
        
        def pair_key(i, j):
            return (i, j) if i < j else (j, i)
        
        iteration = 1
        changed = True
        
        while changed:
            changed = False
            iter_text = Text(f"Iteration {iteration}:", font_size=24, weight=BOLD)
            iter_text.next_to(explanation, DOWN, buff=0.5).to_edge(LEFT)
            self.play(Write(iter_text))
            
            new_marks = []
            examples_shown = []
            
            n = len(states)
            for i in range(n):
                for j in range(i + 1, n):
                    if (i, j) in marked:
                        continue
                        
                    p, q = states[i], states[j]
                    trigger_found = False
                    trigger_symbol = None
                    trigger_pair = None
                    
                    for a in alphabet:
                        p_next = delta[(p, a)]
                        q_next = delta[(q, a)]
                        p_next_idx, q_next_idx = index[p_next], index[q_next]
                        
                        if p_next_idx == q_next_idx:
                            continue
                            
                        next_pair = pair_key(p_next_idx, q_next_idx)
                        if next_pair in marked:
                            trigger_found = True
                            trigger_symbol = a
                            trigger_pair = next_pair
                            break
                    
                    if trigger_found and len(examples_shown) < 2:  # Show max 2 examples per iteration
                        # Show the reasoning for this pair
                        p_next = delta[(p, trigger_symbol)]
                        q_next = delta[(q, trigger_symbol)]
                        
                        reason_text = Text(
                            f"({p},{q}): On '{trigger_symbol}' → ({p_next},{q_next}) [marked] → mark ({p},{q})",
                            font_size=20, color=YELLOW
                        )
                        reason_text.next_to(iter_text, DOWN, buff=0.2).to_edge(LEFT)
                        
                        # Highlight the dependency
                        dep_cell = mapping[trigger_pair]
                        cur_cell = mapping[(i, j)]
                        
                        dep_highlight = SurroundingRectangle(dep_cell[0], color=YELLOW, stroke_width=3)
                        cur_highlight = SurroundingRectangle(cur_cell[0], color=BLUE, stroke_width=3)
                        
                        self.play(Write(reason_text))
                        self.play(Create(dep_highlight), Create(cur_highlight))
                        self.wait(1)
                        
                        # Create the cross
                        cross = Cross(cur_cell[0], stroke_color=RED, stroke_width=6)
                        new_marks.append(cross)
                        self.play(Create(cross))
                        self.wait(0.5)
                        
                        # Clean up highlights
                        self.play(FadeOut(dep_highlight), FadeOut(cur_highlight), FadeOut(reason_text))
                        
                        marked.add((i, j))
                        changed = True
                        examples_shown.append((p, q))
                    
                    elif trigger_found:
                        # Mark without detailed animation for remaining pairs
                        cross = Cross(mapping[(i, j)][0], stroke_color=RED, stroke_width=6)
                        new_marks.append(cross)
                        marked.add((i, j))
                        changed = True
            
            # Create remaining marks for this iteration
            if len(new_marks) > len(examples_shown):
                remaining_crosses = new_marks[len(examples_shown):]
                if remaining_crosses:
                    self.play(*[Create(cross) for cross in remaining_crosses])
            
            self.play(FadeOut(iter_text))
            iteration += 1
            
            if iteration > 5:  # Safety break
                break
        
        final_text = Text("No more pairs can be marked - algorithm complete!", 
                         font_size=24, color=GREEN)
        final_text.next_to(explanation, DOWN, buff=0.5).to_edge(LEFT)
        self.play(Write(final_text))
        self.wait(2)
        
        self.play(FadeOut(explanation), FadeOut(final_text))

    def _step_3_equivalence_classes(self, states, alphabet, finals, delta, grid):
        """Step 3: Show final equivalence classes from unmarked pairs"""
        step_title = Text("Step 3: Extract Equivalence Classes", font_size=32)
        step_title.to_edge(UP)
        
        explanation = VGroup(
            Text("Unmarked pairs represent equivalent states", font_size=24),
            Text("Group states that are pairwise equivalent", font_size=24, color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT)
        explanation.next_to(step_title, DOWN, buff=0.3).to_edge(LEFT)
        
        self.play(Transform(self.mobjects[0], step_title))
        self.play(FadeIn(explanation))
        self.wait(1)
        
        # Compute equivalence classes
        classes = self._compute_equivalence_classes(states, alphabet, finals, delta)
        
        # Create visual representation
        classes_group = self._create_equivalence_display(classes)
        classes_group.next_to(grid, RIGHT, buff=1.2).align_to(grid, UP)
        
        # Show unmarked pairs first
        unmarked_pairs = self._get_unmarked_pairs(states, alphabet, finals, delta)
        unmarked_text = Text(f"Unmarked pairs: {', '.join(unmarked_pairs)}", 
                           font_size=20, color=BLUE)
        unmarked_text.next_to(explanation, DOWN, buff=0.5).to_edge(LEFT)
        
        self.play(Write(unmarked_text))
        self.wait(1)
        
        # Show equivalence classes
        self.play(FadeIn(classes_group))
        self.wait(2)
        
        # Final result
        result_text = Text(f"Minimized DFA: {len(classes)} states (was {len(states)})", 
                          font_size=24, color=GREEN, weight=BOLD)
        result_text.next_to(unmarked_text, DOWN, buff=0.5).to_edge(LEFT)
        
        self.play(Write(result_text))
        self.wait(2)
        
        self.play(FadeOut(explanation), FadeOut(unmarked_text), FadeOut(result_text))

    def _show_summary(self):
        """Final summary scene"""
        title = Text("Table-Filling Algorithm Complete!", font_size=36, color=GREEN)
        title.to_edge(UP)
        
        summary = VGroup(
            Text("✓ Original DFA: 6 states {A,B,C,D,E,F}", font_size=24),
            Text("✓ Final/Non-final marking: 9 pairs marked", font_size=24),
            Text("✓ Iterative marking: Additional pairs marked", font_size=24),
            Text("✓ Minimized DFA: 3 states", font_size=24, color=GREEN),
            Text("", font_size=12),  # spacer
            Text("Equivalence Classes:", font_size=26, weight=BOLD),
            Text("• {A, B} - Non-accepting states", font_size=22),
            Text("• {C, D, E} - Accepting states", font_size=22),
            Text("• {F} - Trap state", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        summary.next_to(title, DOWN, buff=0.8)
        
        self.play(Write(title))
        self.wait(1)
        self.play(FadeIn(summary, shift=UP*0.3))
        self.wait(4)
        
        # Final fade out
        self.play(FadeOut(VGroup(*self.mobjects)))

    # Helper methods
    def _build_triangle_table(self, states):
        """Build the triangular table for state pairs"""
        n = len(states)
        mapping = {}  # (i,j) with i<j -> cell VGroup

        rows = []
        for i in range(n - 1):
            row_cells = []
            for j in range(i + 1, n):
                label = f"({states[i]},{states[j]})"
                rect = RoundedRectangle(corner_radius=0.08, width=2.0, height=0.8)
                txt = Text(label, font_size=20)
                cell = VGroup(rect, txt)
                txt.move_to(rect.get_center())
                row_cells.append(cell)
                mapping[(i, j)] = cell
            
            # Arrange row with proper spacing
            row_group = VGroup(*row_cells).arrange(RIGHT, buff=0.15)
            rows.append(row_group)

        # Arrange rows to form triangle
        grid = VGroup(*rows).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        
        # Adjust positioning to create cleaner triangle
        for i, row in enumerate(grid):
            row.shift(RIGHT * i * 1.1)
            
        return mapping, grid

    def _get_marked_pairs(self, states, finals):
        """Get initially marked pairs (final vs non-final)"""
        marked = set()
        n = len(states)
        for i in range(n):
            for j in range(i + 1, n):
                p, q = states[i], states[j]
                if (p in finals) != (q in finals):
                    marked.add((i, j))
        return marked
    
    def _get_unmarked_pairs(self, states, alphabet, finals, delta):
        """Get list of unmarked pairs as strings"""
        marked = self._get_marked_pairs(states, finals)
        index = {s: i for i, s in enumerate(states)}
        
        def pair_key(i, j):
            return (i, j) if i < j else (j, i)
        
        # Run table filling algorithm to completion
        changed = True
        while changed:
            changed = False
            n = len(states)
            for i in range(n):
                for j in range(i + 1, n):
                    if (i, j) in marked:
                        continue
                    p, q = states[i], states[j]
                    for a in alphabet:
                        p_next = delta[(p, a)]
                        q_next = delta[(q, a)]
                        p_idx, q_idx = index[p_next], index[q_next]
                        if p_idx != q_idx and pair_key(p_idx, q_idx) in marked:
                            marked.add((i, j))
                            changed = True
                            break
        
        # Collect unmarked pairs
        unmarked = []
        n = len(states)
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) not in marked:
                    unmarked.append(f"({states[i]},{states[j]})")
        
        return unmarked

    def _compute_equivalence_classes(self, states, alphabet, finals, delta):
        """Compute equivalence classes using Union-Find"""
        marked = self._get_marked_pairs(states, finals)
        index = {s: i for i, s in enumerate(states)}
        
        def pair_key(i, j):
            return (i, j) if i < j else (j, i)
        
        # Complete table filling
        changed = True
        while changed:
            changed = False
            n = len(states)
            for i in range(n):
                for j in range(i + 1, n):
                    if (i, j) in marked:
                        continue
                    p, q = states[i], states[j]
                    for a in alphabet:
                        p_next = delta[(p, a)]
                        q_next = delta[(q, a)]
                        p_idx, q_idx = index[p_next], index[q_next]
                        if p_idx != q_idx and pair_key(p_idx, q_idx) in marked:
                            marked.add((i, j))
                            changed = True
                            break
        
        # Build equivalence classes using Union-Find
        parent = {s: s for s in states}
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(a, b):
            root_a, root_b = find(a), find(b)
            if root_a != root_b:
                parent[root_b] = root_a
        
        # Union unmarked pairs
        n = len(states)
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) not in marked:
                    union(states[i], states[j])
        
        # Group by root
        groups = {}
        for s in states:
            root = find(s)
            if root not in groups:
                groups[root] = []
            groups[root].append(s)
        
        return [sorted(group) for group in groups.values()]

    def _create_equivalence_display(self, classes):
        """Create visual display of equivalence classes"""
        colors = [BLUE, GREEN, ORANGE, PURPLE, TEAL, GOLD]
        
        title = Text("Equivalence Classes:", font_size=26, weight=BOLD)
        
        class_items = []
        for idx, cls in enumerate(classes):
            color = colors[idx % len(colors)]
            
            # Class label and members
            class_label = Text(f"Class {idx + 1}:", font_size=22)
            members_text = Text(f"{{{', '.join(cls)}}}", font_size=22, color=color)
            
            # Add description based on class properties
            if all(s in {"C", "D", "E"} for s in cls):
                desc = Text("(Accepting)", font_size=18, color=GREEN)
            elif all(s in {"A", "B"} for s in cls):
                desc = Text("(Non-accepting)", font_size=18, color=RED)
            elif "F" in cls:
                desc = Text("(Trap state)", font_size=18, color=GRAY)
            else:
                desc = Text("", font_size=18)
            
            class_row = VGroup(class_label, members_text, desc).arrange(RIGHT, buff=0.3)
            class_items.append(class_row)
        
        classes_list = VGroup(*class_items).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        
        # Create surrounding box
        content = VGroup(title, classes_list).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        box = SurroundingRectangle(content, color=WHITE, buff=0.4)
        
        return VGroup(content, box)
