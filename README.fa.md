<div align="center">
  <img src=".github/readme/banner.png" alt="SOLID in Python" width="100%">
</div>

<p align="center"><a href="README.md">English</a> · <a href="https://ardavanshamroshan.github.io/designpatterns/fa/">راهنمای فارسی</a> · <a href="README.md#check-all-five-examples">هر پنج مثال</a></p>

<h1 dir="rtl" lang="fa">الگوهای طراحی و اصول SOLID در پایتون</h1>

<p dir="rtl" lang="fa">برای هر یک از پنج اصل SOLID یک مثال پایتون نوشته‌ام تا ببینید تغییر پیاده‌سازی چه اثری بر کد فراخوان دارد. در <a href="solid/liskov/main.py">مثال جانشینی لیسکوف</a> تابع ارتفاع مستطیل را تغییر می‌دهد و انتظار دارد عرض ثابت بماند. اگر مربع را جایگزین مستطیل کنیم چه می‌شود؟</p>

<h2 dir="rtl" lang="fa">اجرای مثال</h2>

<p dir="rtl" lang="fa">در ریشهٔ مخزن با پایتون ۳٫۱۴ یا جدیدتر و uv این دو دستور را اجرا کنید.</p>

```bash
uv sync
uv run lsp
```

```text
Expected: 20, Actual: 20
Expected: 50, Actual: 100
```

<p dir="rtl" lang="fa">در حالت دوم، تغییر ارتفاع به ۱۰ عرض مربع را هم به ۱۰ می‌رساند. به همین دلیل مساحت ۱۰۰ می‌شود، در حالی که کد فراخوان انتظار ۵۰ را داشت.</p>
