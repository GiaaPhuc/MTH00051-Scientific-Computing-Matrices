# File: part2/manim_scene.py
from manim import *
import numpy as np
from decomposition import lu_decomposition
from diagonalization import diagonalize

class MatrixVisual(Scene):
    def construct(self):
        # 1. Giới thiệu ma trận A [cite: 181]
        A_raw = [[4, 3], [6, 3]]
        L_raw, U_raw = lu_decomposition(A_raw)
        
        title = Text("Minh họa Phân rã LU và Chéo hóa", color=BLUE).scale(0.8)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))

        # 2. Trực quan hóa LU [cite: 182]
        m_a = Matrix(A_raw).scale(0.7)
        lbl_a = MathTex("A =").next_to(m_a, LEFT)
        self.play(Write(lbl_a), FadeIn(m_a))
        self.wait(1)

        m_l = Matrix(L_raw, color=GREEN).scale(0.7)
        m_u = Matrix(U_raw, color=YELLOW).scale(0.7)
        group_lu = VGroup(m_l, m_u).arrange(RIGHT, buff=0.5).shift(RIGHT * 2)
        eq = MathTex("=").next_to(group_lu, LEFT)

        self.play(m_a.animate.to_edge(LEFT), Write(eq), FadeIn(group_lu))
        self.wait(2)
        self.play(FadeOut(m_a), FadeOut(lbl_a), FadeOut(eq), FadeOut(group_lu))

        # 3. Trực quan hóa Chéo hóa [cite: 184]
        diag_text = Text("Phép phân tích: A = PDP⁻¹", font_size=30).to_edge(UP)
        self.play(Transform(title, diag_text))
        # (Thêm các bước hiển thị P và D tại đây...)
        self.wait(2)