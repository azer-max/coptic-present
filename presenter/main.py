import customtkinter as ctk
import json
import arabic_reshaper
from bidi.algorithm import get_display
from PIL import Image, ImageTk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CopticPresenter(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("⛪ عرض العبادة القبطي - Presenter")
        self.attributes('-fullscreen', True)   # زي PowerPoint بالضبط
        self.bind("<Escape>", lambda e: self.destroy())

        self.current_slide = 0
        self.slides = []
        self.load_data()

        # Sidebar Menu مع Hover + Animation
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(self.sidebar, text="الفئات", font=("Arial", 20)).pack(pady=20)

        for lit in self.liturgies.keys():
            btn = ctk.CTkButton(self.sidebar, text=lit, 
                              hover_color="#FF9900", corner_radius=10,
                              command=lambda l=lit: self.load_liturgy(l))
            btn.pack(pady=8, padx=20, fill="x")

        # Main Slide Area (يشبه شريحة PowerPoint)
        self.slide_frame = ctk.CTkFrame(self)
        self.slide_frame.pack(side="right", fill="both", expand=True)

        self.title_label = ctk.CTkLabel(self.slide_frame, text="", font=("Arial", 36))
        self.title_label.pack(pady=30)

        self.text_label = ctk.CTkLabel(self.slide_frame, text="", font=("Arial", 28), 
                                       wraplength=900, justify="center")
        self.text_label.pack(pady=20)

        # Navigation (كليك + أسهم)
        self.bind("<Right>", lambda e: self.next_slide())
        self.bind("<Left>", lambda e: self.prev_slide())
        self.slide_frame.bind("<Button-1>", lambda e: self.next_slide())

        self.show_slide(0)

    def reshape_arabic(self, text):
        reshaped = arabic_reshaper.reshape(text)
        return get_display(reshaped)

    def load_data(self):
        with open('data/liturgies.json', encoding='utf-8') as f:
            self.liturgies = json.load(f)

    def load_liturgy(self, name):
        self.slides = self.liturgies[name]
        self.current_slide = 0
        self.show_slide(0)

    def show_slide(self, index):
        if not self.slides: return
        slide = self.slides[index]

        # Arabic reshape
        title = self.reshape_arabic(slide['title_ar'])
        text = self.reshape_arabic(slide['text_ar'])

        self.title_label.configure(text=title)
        self.text_label.configure(
            text=f"{text}\n\n{slide.get('text_coptic', '')}\n\n{slide.get('text_en', '')}"
        )

    def next_slide(self):
        self.current_slide = (self.current_slide + 1) % len(self.slides)
        self.show_slide(self.current_slide)

    def prev_slide(self):
        self.current_slide = (self.current_slide - 1) % len(self.slides)
        self.show_slide(self.current_slide)

if __name__ == "__main__":
    app = CopticPresenter()
    app.mainloop()