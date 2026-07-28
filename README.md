# Icon Builder

Автоматична генерація всіх необхідних іконок із одного master-файлу.

---

## Вимоги

- Python 3.11+
- Pillow

---

## Встановлення

```bash
pip install -r requirements.txt
```

---

## Структура проєкту

```
IconBuilder/

├── master/
│   ├── smart_switch/
│   │   └── icon.png
│   ├── smart_socket/
│   │   └── icon.png
│   ├── smart_home/
│   │   └── icon.png
│   └── ...

├── output/

├── src/

├── build_icons.py

└── requirements.txt
```

---

## Запуск

```bash
python build_icons.py
```

---

## Результат

```
output/

├── smart_switch/
│   ├── png/
│   │   ├── 256.png
│   │   ├── 512.png
│   │   └── 1024.png
│   │
│   ├── favicon/
│   │   ├── favicon.ico
│   │   ├── favicon-16.png
│   │   ├── favicon-32.png
│   │   └── favicon-48.png
│   │
│   ├── apple/
│   │   └── apple-touch-icon.png
│   │
│   ├── android/
│   │   ├── android-chrome-192.png
│   │   └── android-chrome-512.png
│   │
│   └── webp/
│       └── icon.webp
│
├── smart_socket/
├── smart_home/
└── ...
```

---

## Підтримувані формати

### PNG

- 256×256
- 512×512
- 1024×1024

### Favicon

- favicon.ico
- favicon-16.png
- favicon-32.png
- favicon-48.png

### Apple

- apple-touch-icon.png

### Android

- android-chrome-192.png
- android-chrome-512.png

### WebP

- icon.webp

---

## Як додати нову категорію

Створіть нову папку:

```
master/
    smart_lock/
        icon.png
```

Після цього виконайте:

```bash
python build_icons.py
```

Icon Builder автоматично знайде нову категорію та згенерує всі необхідні формати.

# IconBuilder

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey.svg)
![Status](https://img.shields.io/badge/Status-Stable-success.svg)

Universal icon generator for websites, mobile applications and PWA.

IconBuilder automatically creates all required icon sizes from a single master image, generates optimized WebP versions, prepares HTML snippets, creates ZIP archives, and builds a complete branding package.

---

# Features

- Generate all common favicon sizes
- Generate Apple Touch Icons
- Generate Android Chrome Icons
- Generate Microsoft Tile Icons
- Generate WebP versions
- Automatic logo generation
- White logo generation
- Dark logo generation
- Multiple logo sizes
- HTML integration example
- Automatic ZIP package creation
- HTML report generation
- Clean project structure
- High quality Lanczos scaling
- Transparent PNG support
- Batch processing

---

# Requirements

- Python 3.10+
- Pillow

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Project Structure

```text
IconBuilder/

│
├── branding/
│   └── logo.png
│
├── master/
│   ├── smart_switch/
│   │   └── icon.png
│   │
│   ├── smart_socket/
│   │   └── icon.png
│   │
│   └── ...
│
├── output/
│
├── src/
│
├── templates/
│
├── report/
│
├── builder.py
├── main.py
├── requirements.txt
└── README.md
```

---

# Input

Each category contains one master PNG image.

Example:

```text
master/

    smart_switch/
        icon.png

    smart_socket/
        icon.png

    smart_light/
        icon.png
```

Recommended master image:

- PNG
- Transparent background
- Square image
- 1024×1024 px or larger

---

# Branding

Place your website logo here:

```text
branding/

    logo.png
```

The logo may be horizontal or vertical.

Generated automatically:

```text
branding/

    logo.png
    logo_white.png
    logo_dark.png

    logo_1024.png
    logo_512.png
    logo_256.png
    logo_128.png
```

All resized logos preserve aspect ratio.

---

# Running

```bash
python main.py
```

---

# Output

Example output:

```text
output/

│
├── branding/
│
├── smart_switch/
│
├── smart_socket/
│
├── smart_light/
│
├── report.html
│
└── zip/
```

---

# Generated Icons

Each category contains:

```text
favicon.ico

favicon-16x16.png
favicon-32x32.png
favicon-48x48.png

apple-touch-icon.png

android-chrome-192x192.png
android-chrome-512x512.png

mstile-150x150.png

icon.webp

example.html
```

Additional sizes can easily be added.

---

# ZIP Packages

Every category receives its own archive.

Example:

```text
zip/

    smart_switch.zip

    smart_socket.zip

    smart_light.zip
```

Each archive contains all generated icons.

---

# HTML Example

Generated automatically:

```html
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
```

Simply copy into your website.

---

# Report

After generation:

```text
report.html
```

Contains:

- processed categories
- generated files
- package information
- generation summary

---

# Image Processing

IconBuilder uses:

- Lanczos resampling
- Alpha transparency preservation
- Automatic proportional logo scaling
- PNG optimization
- High-quality downscaling

---

# Supported Formats

Input:

- PNG

Output:

- PNG
- ICO
- WEBP
- ZIP
- HTML

---

# Advantages

✔ One master image

✔ Automatic icon generation

✔ Automatic logo package

✔ High quality scaling

✔ Transparent PNG support

✔ Ready for websites

✔ Ready for OpenCart

✔ Ready for WordPress

✔ Ready for Laravel

✔ Ready for custom CMS

---

# Typical Workflow

```text
Create icon
        │
        ▼
Put into master/
        │
        ▼
Run main.py
        │
        ▼
Generated icons
        │
        ▼
ZIP package
        │
        ▼
Upload to website
```

---

# Example

Input:

```text
master/

    smart_switch/
        icon.png
```

Output:

```text
output/

    smart_switch/

        favicon.ico

        favicon-16x16.png

        favicon-32x32.png

        apple-touch-icon.png

        android-chrome-192x192.png

        android-chrome-512x512.png

        mstile-150x150.png

        icon.webp

        example.html
```

---

# Performance

Typical generation speed:

- dozens of categories processed within seconds
- all icons generated automatically
- ZIP archives created automatically
- HTML report generated automatically

---

# License

MIT License

Free for personal and commercial use.

---

# Author

Developed with Python and Pillow.
Written by Yevgenyi Storozhenko

Version: v1.0.0

**IconBuilder v1.0**
