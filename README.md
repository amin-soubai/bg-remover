<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:a8d63b,100:c6f24e&height=200&section=header&text=Background%20Remover&fontSize=58&fontColor=0c0c10&fontAlignY=38&desc=AI-powered%20%C2%B7%20100%25%20local%20%C2%B7%20zero%20cost&descAlignY=60&descSize=16&descColor=0c0c10" width="100%"/>
</div>

<div align="center">

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-c6f24e?style=for-the-badge&logo=python&logoColor=0c0c10)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-a8d63b?style=for-the-badge&logo=flask&logoColor=0c0c10)](https://flask.palletsprojects.com/)
[![rembg](https://img.shields.io/badge/rembg-U²Net%20%2F%20BiRefNet-9bc230?style=for-the-badge)](https://github.com/danielgatis/rembg)
[![License](https://img.shields.io/badge/License-MIT-edededf?style=for-the-badge)](LICENSE)

<br/>

> **Remove image backgrounds with AI — locally, free, and at full quality.**
> No watermarks. No resolution limits. Your images never leave your machine.

<br/>

**[🇬🇧 English](#-english) · [🇪🇸 Español](#-español)**

<br/>

</div>

---

## 🇬🇧 English

<br/>

### ✦ Why this exists

Most free background removers online add **watermarks**, **cap your resolution**, or **upload your photos to their servers**. This one doesn't.

It runs a state-of-the-art AI model (**U²-Net / BiRefNet** via `rembg`) entirely on **your own computer**. Full resolution, no watermark, completely private, and free forever.

<br/>

### ✦ Features

<br/>

<div align="center">

| | Feature | Details |
|:---:|---|---|
| 🎯 | **AI background removal** | Powered by U²-Net / BiRefNet |
| 💎 | **Full quality** | No resolution cap, no watermark |
| 🔒 | **100% private** | Images processed locally, never uploaded |
| ⚙️ | **3 quality modes** | Balanced · Top quality · Classic |
| ✂️ | **Clean edges** | Alpha matting for fine details like hair |
| 🔍 | **Before / after slider** | Compare results interactively |
| 🌐 | **Bilingual UI** | English / Spanish, one-click switch |
| 🆓 | **Free forever** | No accounts, no API keys, no limits |

</div>

<br/>

### ✦ Quality modes

<div align="center">

| Mode | Model | Speed | Quality |
|:---:|:---:|:---:|:---:|
| **Balanced** | `isnet-general-use` | ⚡ Fast | ⭐⭐⭐⭐ |
| **Top quality** | `birefnet-general` | 🐢 Slower | ⭐⭐⭐⭐⭐ |
| **Classic** | `u2net` | ⚡⚡ Fastest | ⭐⭐⭐ |

</div>

<br/>

### ✦ Installation

```bash
# Clone
git clone https://github.com/amin-soubai/bg-remover.git
cd bg-remover

# (Recommended) virtual environment
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows

# Install
pip install -r requirements.txt

# Run
python app.py
```

Open **[http://localhost:8001](http://localhost:8001)** — done.

> [!NOTE]
> The first time you use each quality mode, `rembg` downloads the model
> automatically (a few MB). You only need internet for that first run —
> afterwards it works fully offline.

<br/>

### ✦ How to use

```
1  →  Drag & drop an image  ( or click to browse )
2  →  Pick a quality mode
3  →  Wait a few seconds while the AI works
4  →  Drag the slider to compare before / after
5  →  Download your transparent PNG
```

<br/>

### ✦ Project structure

```
bg-remover/
├─ app.py              ← Flask server · runs the AI model
├─ requirements.txt    ← Python dependencies
└─ static/
   └─ index.html       ← Entire frontend · one file · no build
```

<br/>

> [!WARNING]
> **Local use only.** This app has no authentication or rate limiting.
> Do not expose it on a public server.

<br/>

---

## 🇪🇸 Español

<br/>

### ✦ Por qué existe

La mayoría de webs gratuitas para quitar fondos meten **marca de agua**, **limitan la resolución** o **suben tus fotos a sus servidores**. Esta no.

Ejecuta un modelo de IA de última generación (**U²-Net / BiRefNet** vía `rembg`) completamente en **tu propio ordenador**. Resolución completa, sin marca de agua, totalmente privado y gratis para siempre.

<br/>

### ✦ Características

<br/>

<div align="center">

| | Función | Detalle |
|:---:|---|---|
| 🎯 | **Eliminación con IA** | Con tecnología U²-Net / BiRefNet |
| 💎 | **Calidad completa** | Sin límite de resolución ni marca de agua |
| 🔒 | **100% privado** | Imágenes procesadas en local, nunca se suben |
| ⚙️ | **3 modos de calidad** | Equilibrado · Máxima · Clásico |
| ✂️ | **Bordes limpios** | Alpha matting para detalles finos como el pelo |
| 🔍 | **Slider antes / después** | Compara el resultado de forma interactiva |
| 🌐 | **Interfaz bilingüe** | Español / inglés con un clic |
| 🆓 | **Gratis para siempre** | Sin cuentas, sin claves API, sin límites |

</div>

<br/>

### ✦ Modos de calidad

<div align="center">

| Modo | Modelo | Velocidad | Calidad |
|:---:|:---:|:---:|:---:|
| **Equilibrado** | `isnet-general-use` | ⚡ Rápido | ⭐⭐⭐⭐ |
| **Máxima** | `birefnet-general` | 🐢 Más lento | ⭐⭐⭐⭐⭐ |
| **Clásico** | `u2net` | ⚡⚡ El más rápido | ⭐⭐⭐ |

</div>

<br/>

### ✦ Instalación

```bash
# Clonar
git clone https://github.com/amin-soubai/bg-remover.git
cd bg-remover

# (Recomendado) entorno virtual
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows

# Instalar
pip install -r requirements.txt

# Arrancar
python app.py
```

Abre **[http://localhost:8001](http://localhost:8001)** — listo.

> [!NOTE]
> La primera vez que uses cada modo, `rembg` descarga el modelo
> automáticamente (unos MB). Solo necesitas internet esa primera vez —
> después funciona totalmente offline.

<br/>

### ✦ Cómo usar

```
1  →  Arrastra una imagen  ( o haz clic para elegir )
2  →  Elige un modo de calidad
3  →  Espera unos segundos mientras la IA trabaja
4  →  Mueve el slider para comparar antes / después
5  →  Descarga tu PNG con transparencia
```

<br/>

### ✦ Estructura

```
bg-remover/
├─ app.py              ← Servidor Flask · ejecuta el modelo de IA
├─ requirements.txt    ← Dependencias Python
└─ static/
   └─ index.html       ← Frontend completo · un archivo · sin build
```

<br/>

> [!WARNING]
> **Solo uso local.** Esta app no tiene autenticación ni rate limiting.
> No la expongas en un servidor público.

<br/>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:c6f24e,100:a8d63b&height=100&section=footer" width="100%"/>

<sub>Made with 💚 in Spain · MIT License</sub>

</div>
