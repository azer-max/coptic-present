import json
from django.http import JsonResponse
from .models import Liturgy, Prayer

def export_json(request):
    data = {}
    for lit in Liturgy.objects.all():
        data[lit.title] = [
            {
                "title_ar": p.title_ar, "text_ar": p.text_ar,
                "title_coptic": p.title_coptic, "text_coptic": p.text_coptic,
                "title_en": p.title_en, "text_en": p.text_en
            } for p in lit.prayers.all().order_by('liturgyprayerorder__order')
        ]
    with open('../data/liturgies.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return JsonResponse({"status": "exported"})