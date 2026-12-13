# Coptic Present

Fullscreen Arabic presenter for Coptic liturgies, plus a Django admin that stores prayers and imports PowerPoint.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Presenter (from `presenter/`):

```bash
python3 main.py
```

Escape exits fullscreen.

Django admin is `django_admin/` (`manage.py`). Point it at the same liturgy data you want on screen. `liturgy/import_pptx.py` loads a `.pptx` into prayers.

## Algorithm

1. Django models: `Category`, `Prayer` (Arabic, Coptic, English), and `Liturgy`. `LiturgyPrayerOrder` sets slide order. Admin uses `django-admin-sortable2`.
2. The presenter loads that liturgy list into the sidebar.
3. Choosing a liturgy fills `slides`. The main frame shows the title and body.
4. Arabic lines are reshaped and reordered (`arabic_reshaper`, `python-bidi`) so Tk draws RTL text.
5. Next/previous moves `current_slide`. This is a local desktop window, not a website.

## Stack

- Python, CustomTkinter, Pillow
- Django 5, django-admin-sortable2, python-pptx
