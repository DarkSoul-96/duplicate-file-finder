# Duplicate File Finder 🔍

[![CI](https://github.com/DarkSoul-96/duplicate-file-finder/actions/workflows/ci.yml/badge.svg)](https://github.com/DarkSoul-96/duplicate-file-finder/actions/workflows/ci.yml)

A tiny, dependency-free Python tool that finds duplicate files by **content**
(SHA-256), not by name. It is **read-only** — it never deletes or moves
anything; it just shows you the groups so you can decide.

> **Disclosure:** This project was built with AI assistance under Mohamed's
> supervision and review — it was not written by his own hand. Nobody should
> be deceived about that.

## Why

Downloads folders fill up with `file (1).pdf`, `file (2).pdf`… Same content,
different names. This tool groups files by size first (fast), then hashes only
the same-size candidates, so scanning a big folder stays quick.

## Usage

```bash
python3 duplicate_finder.py ~/Downloads
python3 duplicate_finder.py ~/Pictures --min-size 1048576   # only files ≥ 1 MiB
python3 duplicate_finder.py . --json                        # machine-readable
```

Example output:

```
3 copies · 2.4 MiB each · wasted 4.8 MiB
  /home/you/Downloads/report.pdf
  /home/you/Downloads/report (1).pdf
  /home/you/Desktop/report-copy.pdf

1 duplicate group(s), 4.8 MiB could be reclaimed.
Nothing was deleted — review the list and remove copies yourself.
```

## Tests

```bash
python3 -m pytest tests/ -q
```

## Requirements

Python 3.9+ — standard library only, nothing to install.

## License

MIT — see [LICENSE](LICENSE).

---

# مكتشف الملفات المكررة 🔍

أداة بايثون صغيرة بدون أي مكتبات خارجية، تجد الملفات المكررة حسب **المحتوى**
(SHA-256) لا حسب الاسم. الأداة للقراءة فقط — لا تحذف ولا تنقل أي شيء، بل تعرض
لك المجموعات المكررة وأنت تقرر.

> **إفصاح:** هذا المشروع صُنع بمساعدة الذكاء الاصطناعي وتحت إشراف محمد
> ومراجعته، لا أنه كتبه بيده، حتى لا يُخدع أحد.

## الاستخدام

```bash
python3 duplicate_finder.py ~/Downloads
python3 duplicate_finder.py ~/Pictures --min-size 1048576
python3 duplicate_finder.py . --json
```

تجمع الأداة الملفات حسب الحجم أولًا (سريع)، ثم تحسب بصمة الملفات المتساوية
الحجم فقط، فلا تقرأ الملفات الكبيرة الفريدة أبدًا.

## الترخيص

MIT — انظر [LICENSE](LICENSE).
