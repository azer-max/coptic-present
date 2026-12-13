from pptx import Presentation
from liturgy.models import Prayer, Category
import sys

def import_from_pptx(pptx_path):
    prs = Presentation(pptx_path)
    cat, _ = Category.objects.get_or_create(name_ar="مستورد من PPT")
    
    for i, slide in enumerate(prs.slides):
        title = slide.shapes.title.text if slide.shapes.title else f"Slide {i+1}"
        text = ""
        for shape in slide.shapes:
            if shape.has_text_frame:
                text += shape.text_frame.text + "\n"
        
        Prayer.objects.create(
            title_ar=title,
            text_ar=text,
            category=cat,
            order=i
        )
    print("✅ تم الاستيراد بنجاح!")

if __name__ == "__main__":
    import_from_pptx(sys.argv[1])  # python import_pptx.py myfile.pptx