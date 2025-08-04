from manim import *

class PtolemyTheoremClean(Scene):
    def construct(self):
        # --- CONFIGURATION ---
        # We'll use a two-panel layout.
        # Left side for the diagram, right side for text.
        diagram_center = LEFT * 3.5
        text_center = RIGHT * 3
        # Set a background color - a dark slate grey for a modern look
        self.camera.background_color = "#2c3e50"
        # --- SCENE 1: INTRODUCTION ---
        
        # Title
        title = Title("Ptolemy's Theorem")
        self.play(Write(title))
        self.wait()

        # Create the geometric objects on the left
        circle = Circle(radius=2.2, color=BLUE).move_to(diagram_center)
        A = circle.point_at_angle(1.3*PI / 4)
        B = circle.point_at_angle(1.9 * PI / 4)
        C = circle.point_at_angle(4.6 * PI / 4)
        D = circle.point_at_angle(7.1 * PI / 4)
        
        quad = Polygon(A, B, C, D, color=WHITE, stroke_width=3)
        diag1 = Line(A, C, color=YELLOW)
        diag2 = Line(B, D, color=YELLOW)
        
        labels = VGroup(
            MathTex("A").next_to(A, UR, buff=0.1),
            MathTex("B").next_to(B, UL, buff=0.1),
            MathTex("C").next_to(C, DL, buff=0.1),
            MathTex("D").next_to(D, DR, buff=0.1),
        )
        diagram = VGroup(circle, quad, diag1, diag2, labels)

        # Animate the diagram on the left
        self.play(
            Create(circle),
            Create(quad),
            Write(labels),
            run_time=2
        )
        self.play(Create(VGroup(diag1, diag2)))
        self.wait()

        # Display the theorem statement and formula on the right
        statement_header = Text("The Theorem", font_size=36).move_to(text_center + UP * 2.5)
        statement_text = Tex(
            r"For a cyclic quadrilateral,\\ the sum of the",
            r"products of opposite sides\\ is equal to the",
            r"product of the diagonals.",
            font_size=32
        ).next_to(statement_header, DOWN, buff=0.5)
        
        formula = MathTex(
            "AB \cdot CD"," + ","AD \cdot BC"," = ","AC \cdot BD", 
            font_size=48
        ).next_to(statement_text, DOWN, buff=0.7)
        
        right_panel_intro = VGroup(statement_header, statement_text, formula)

        self.play(Write(right_panel_intro))
        self.wait(2)

        # Briefly highlight to connect diagram and formula
        self.play(Indicate(VGroup(Line(A,B), Line(C,D)), color=ORANGE), Indicate(formula[0], color=ORANGE))
        self.play(Indicate(VGroup(Line(A,D), Line(B,C)), color=GREEN), Indicate(formula[2], color=GREEN))
        self.play(Indicate(VGroup(diag1, diag2), color=YELLOW), Indicate(formula[4], color=YELLOW))
        self.wait(2)

        # --- SCENE 2: THE PROOF ---
        
        # Transition to proof section
        proof_header = Text("The Proof", font_size=36).move_to(statement_header.get_center())
        self.play(
            FadeOut(statement_text, formula),
            Transform(statement_header, proof_header)
        )
        self.wait()

        # Step 1: Construction
        step1_text = Tex(r"\textbf{Step 1: Construction}", font_size=32).next_to(proof_header, DOWN, buff=0.5, aligned_edge=LEFT)
        step1_detail = Tex(r"Construct point K on AC such that \\ $\angle ABK = \angle CBD$", font_size=28).next_to(step1_text, DOWN, buff=0.2, aligned_edge=LEFT)
        
        self.play(Write(VGroup(step1_text, step1_detail)))

        # Animate the construction on the diagram
        K = A + 0.6 * (C - A) # Place K on AC
        dot_K = Dot(K, color=RED)
        label_K = MathTex("K", color=RED).next_to(K, DOWN, buff=0.2)
        line_BK = Line(B, K, color=RED)
        
        angle_ABK = Angle(line_BK, Line(B,A), radius=0.5, color=ORANGE)
        angle_CBD = Angle(Line(B,D),Line(B,C), radius=0.5, color=ORANGE)

        self.play(Create(dot_K), Write(label_K))
        self.play(Create(line_BK))
        self.play(Create(VGroup(angle_ABK, angle_CBD)))
        self.wait(2)

        # Step 2: First Similarity
        step2_text = Tex(r"\textbf{Step 2: Show $\triangle ABK \sim \triangle DBC$}", font_size=32).next_to(step1_detail, DOWN, buff=0.7, aligned_edge=LEFT)
        self.play(Write(step2_text))
        
        # Highlight angles for similarity
        angle_BAK = Angle(Line(A,B), Line(A,C), radius=0.5, color=GREEN) # same as BAC
        angle_BDC = Angle(Line(D,B), Line(D,C), radius=0.5, color=GREEN)
        
        self.play(Indicate(VGroup(angle_ABK, angle_CBD), color=ORANGE))
        self.play(Create(VGroup(angle_BAK, angle_BDC)))
        self.play(Indicate(VGroup(angle_BAK, angle_BDC), color=GREEN))
        self.wait()

        # Show the resulting proportion
        step2_eq = Tex(r"$\implies \frac{AK}{DC} = \frac{AB}{DB}$", font_size=28).next_to(step2_text, DOWN, buff=0.2, aligned_edge=LEFT)
        step2_final_eq = Tex(r"$\implies AB \cdot DC = AK \cdot DB$", font_size=32).next_to(step2_eq, DOWN, buff=0.2, aligned_edge=LEFT)
        self.play(Write(step2_eq))
        self.play(Write(step2_final_eq))
        self.wait(2)
        
        # Clean up angles from diagram
        self.play(FadeOut(angle_ABK, angle_CBD, angle_BAK, angle_BDC))

        # Step 3: Second Similarity
        step3_text = Tex(r"\textbf{Step 3: Show $\triangle ABD \sim \triangle KBC$}", font_size=32).next_to(step2_final_eq, DOWN, buff=0.7, aligned_edge=LEFT)
        self.play(Write(step3_text))

        # Highlight angles for similarity
        angle_ADB = Angle(Line(D,A), Line(D,B), radius=0.5, color=BLUE)
        angle_KCB = Angle(Line(C,K), Line(C,B), radius=0.5, color=BLUE) # same as ACB
        angle_ABD = Angle(Line(B,A), Line(B,D), radius=0.7, color=PINK)
        angle_KBC = Angle(Line(B,C), line_BK, radius=0.7, color=PINK)

        self.play(Create(VGroup(angle_ADB, angle_KCB)))
        self.play(Indicate(VGroup(angle_ADB, angle_KCB), color=BLUE))
        self.play(Create(VGroup(angle_ABD, angle_KBC)))
        self.play(Indicate(VGroup(angle_ABD, angle_KBC), color=PINK))
        self.wait()

        # Show the resulting proportion
        step3_eq = Tex(r"$\implies \frac{AD}{KC} = \frac{BD}{BC}$", font_size=28).next_to(step3_text, DOWN, buff=0.2, aligned_edge=LEFT)
        step3_final_eq = Tex(r"$\implies AD \cdot BC = KC \cdot BD$", font_size=32).next_to(step3_eq, DOWN, buff=0.2, aligned_edge=LEFT)
        self.play(Write(step3_eq))
        self.play(Write(step3_final_eq))
        self.wait(2)

        # Clean up angles from diagram
        self.play(FadeOut(angle_ADB, angle_KCB, angle_ABD, angle_KBC))
        
        # --- SCENE 3: CONCLUSION ---

        # Fade out the steps on the right and bring up the two key equations
        self.play(
            FadeOut(step1_text, step1_detail, step2_text, step2_eq, step3_text, step3_eq),
            step2_final_eq.animate.next_to(circle, DOWN, buff=0.5),
            step3_final_eq.animate.next_to(circle, DOWN*2, buff=0.5)
        )
        self.wait()

        # Add the equations
        step4_text = Tex(r"\textbf{Step 4: Add the results}", font_size=32).next_to(proof_header,DOWN)
        self.play(Write(step4_text))

        sum_eq = MathTex(r"AB \cdot DC + AD \cdot BC = AK \cdot DB + KC \cdot BD", font_size=36).next_to(step4_text, DOWN, buff=0.5)
        self.play(Write(sum_eq))
        self.wait()

        # Factor the equation
        factored_eq = MathTex(r"AB \cdot DC + AD \cdot BC = (AK + KC) \cdot BD", font_size=36).move_to(sum_eq)
        self.play(Transform(sum_eq, factored_eq))
        self.wait()
        
        # Show that AK + KC = AC on the diagram
        ak_line = Line(A, K, color=ORANGE, stroke_width=6)
        kc_line = Line(K, C, color=ORANGE, stroke_width=6)
        self.play(FadeOut(diag1))
        self.play(Create(VGroup(ak_line, kc_line)))
        self.play(Indicate(diag1, color=YELLOW, scale_factor=1.2))
        
        ak_plus_kc_is_ac = MathTex("AK + KC = AC", font_size=36).next_to(sum_eq, DOWN, buff=0.7)
        self.play(Write(ak_plus_kc_is_ac))
        self.wait(2)
        self.play(FadeOut(ak_line, kc_line))

        # Final Result
        final_eq = MathTex("AB \cdot CD + AD \cdot BC = AC \cdot BD", font_size=48).move_to(sum_eq)
        
        self.play(Transform(sum_eq, final_eq))
        self.wait(3)    

        # Fade out everything for a clean end  
        self.play(Indicate(final_eq, color=YELLOW, scale_factor=1.2))
        self.play(
            *[FadeOut(mob)for mob in self.mobjects]
        )   
        self.wait(2)