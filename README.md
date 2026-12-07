# LifeBalance 23 — Website funksional

LifeBalance është një aplikacion personal për menaxhimin e financave dhe qëllimeve, me ndërfaqe responsive në shqip.

## Teknologjitë
- Frontend: HTML5, CSS3, JavaScript
- Backend: Python + Flask
- Databaza: SQLite

## Çfarë mund të bësh
- Shikosh bilancin, të ardhurat dhe shpenzimet.
- Shtosh dhe fshish transaksione.
- Kategorizosh shpenzimet dhe shikosh ndarjen sipas kategorive.
- Krijosh qëllime kursimi, shtosh para në to dhe t'i fshish.
- Përdorësh API-n `/api/summary` për të marrë përmbledhjen financiare në JSON.
- Të dhënat ruhen lokalisht në `lifebalance.db`.

## Instalimi në Windows

1. Instalo Python 3.10 ose më të ri.
2. Hape folderin në VS Code.
3. Krijo virtual environment:

```powershell
py -m venv venv
venv\\Scripts\\activate
```

4. Instalo varësitë:

```powershell
pip install -r requirements.txt
```

5. Nise aplikacionin:

```powershell
python app.py
```

6. Hape në shfletues: http://127.0.0.1:5000

Databaza dhe disa të dhëna demonstrative krijohen automatikisht herën e parë.

## Shënime
Ky është projekt demonstrues lokal. Para publikimit online shto autentikim, CSRF protection, validim më të avancuar dhe konfigurim production (debug=False). Mos vendos të dhëna reale sensitive financiare në një instalim publik pa këto masa.
