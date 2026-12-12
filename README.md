# Semestrálny projekt - Programovanie v Pythone

**Študent:** Oleksii Brykin  
**Názov projektu:** PieBank

Podrobné a aktuálne znenie zadania je na stránke predmetu:  
https://marek-horvath.github.io/python/projekt/

## Zadanie

Navrhnite a implementujte vlastný individuálny projekt v jazyku Python. Téma je voľná, projekt však musí riešiť konkrétny problém alebo poskytovať ucelenú funkcionalitu.

Projekt musí zmysluplne kombinovať minimálne **3 technologické oblasti**, napríklad:

- skriptovanie, súbory alebo automatizácia;
- GUI alebo webové používateľské rozhranie;
- HTTP a externé API;
- databáza;
- spracovanie alebo vizualizácia dát;
- web scraping alebo automatizácia prehliadača;
- web backend;
- iná primeraná Python technológia.

Samotný import knižnice sa nepočíta. Každá zvolená technológia musí riešiť reálnu časť projektu.

## Míľniky a hodnotenie

| Časť | Termín | Body |
| --- | --- | ---: |
| MVP - prvá funkčná verzia | 6. týždeň semestra | 30 |
| Finálna aplikácia | 11.-13. týždeň semestra | 40 |
| Technická dokumentácia PDF | finálne odovzdanie | 20 |
| Približne 5-minútové video | finálne odovzdanie | 10 |
| **Spolu** | | **100** |

MVP musí obsahovať reálny spustiteľný kód a základ hlavnej funkcionality. Nestačí prázdna štruktúra, mockup ani dokument s návrhom.

## Požadovaný obsah repozitára

- zdrojový kód rozdelený do zmysluplných modulov;
- tento `README.md` doplnený o informácie o projekte;
- `pyproject.toml` alebo `requirements.txt`;
- `.gitignore`;
- `.env.example`, ak projekt používa konfiguračné premenné;
- testy primerané typu projektu;
- potrebné assets alebo malé datasety;
- finálna technická dokumentácia v PDF, odporúčane v rozsahu približne 10-15 strán.

Video necommitujte ako veľký binárny súbor do Git repozitára. Spôsob jeho odovzdania bude oznámený samostatne.

## Pravidlá práce

- Commitujte priebežne. Jeden veľký commit na konci sa nepovažuje za priebežnú prácu.
- Projekt musí byť možné spustiť na inom počítači podľa návodu v README.
- Necommitujte heslá, API kľúče, tokeny, osobné dáta ani obsah súboru `.env`.
- Nepoužívajte hardcoded absolútne cesty závislé od vášho počítača.
- Ošetrite neplatné vstupy a bežné chybové situácie.
- Uprednostnite menší funkčný a kvalitný projekt pred veľkým nefunkčným riešením.

## Použitie AI

AI nástroje sú povolené. Za celý odovzdaný projekt však zodpovedáte vy. Musíte rozumieť použitému kódu, vedieť ho vysvetliť, upraviť a obhájiť svoje technické rozhodnutia.

Výraznejšie použitie AI, externých šablón, tutoriálov alebo prevzatého kódu uveďte v dokumentácii. Nepochopenie podstatnej časti riešenia môže viesť k bodovej penalizácii alebo k nesplneniu podmienok predmetu.

## Výskumné spracovanie

Odovzdaný projekt môže byť použitý na pedagogický alebo vedecký výskum. Pred spracovaním budú odstránené priame identifikátory študenta a výsledky budú prezentované iba v anonymizovanej alebo súhrnnej podobe.

---

## O projekte

### Krátky popis

PieBank je webová bankovná aplikácia, v ktorej si používatelia posielajú virtuálne peniaze pomocou používateľského mena príjemcu, bez čísel účtov a kariet.

### Autor

Oleksii Brykin

### Čo projekt rieši

Rýchly prevod peňazí medzi používateľmi bez nutnosti zapamätať si číslo účtu. Stačí zadať username príjemcu a sumu.


### Aktuálna funkcionalita

- Registrácia s validáciou username a hesla (dĺžka, povolené znaky, sila hesla).
- Prihlásenie a odhlásenie (JWT v HttpOnly cookie).
- Nový účet má počiatočný zostatok 100 € (10 000 centov).
- Prevod peňazí podľa username, ošetrenie chýb (neexistujúci príjemca, nedostatok prostriedkov, prevod sebe samému, neplatná suma).
- Webové rozhranie: zostatok, formulár prevodu, história transakcií.
- Databáza transakcií (SQLite), logovanie do súboru.
- Automatizované testy (pytest, pokrytie 88 %) a GitLab CI.

### Plánovaná funkcionalita

- Správa účtu a obnovenie hesla.
- Vyhľadávanie používateľov.
- Migrácie databázy, obmedzenie počtu pokusov o prihlásenie, stránkovanie histórie.

### Použité technologické oblasti

1. **Web backend (FastAPI, Pydantic):** REST endpointy, validácia vstupov, autentifikácia.
2. **Databázy (SQLite, SQLAlchemy):** používatelia a história transakcií.
3. **Používateľské rozhranie (HTML, CSS, JS, Jinja2):** registrácia, prihlásenie, prevody a história.
4. **Testovanie (pytest):** automatizované testy API, súčasť GitLab CI.

## Požiadavky

- Python 3.14+
- uv (https://docs.astral.sh/uv/)

## Inštalácia

```bash
uv sync
cp .env.example .env
```

## Konfigurácia

V súbore `.env` nastavte `SECRET_KEY` na vlastný náhodný reťazec

Ďalšie nastavenia (počiatočný zostatok, názov databázy) sú v `src/piebank/config.py`.
Ak zmeníte modely v `models.py`, zmažte starý `database.db` (migrácie zatiaľ nie sú).


## Spustenie

```bash
uv run src/piebank/entrypoint.py
```

Aplikácia beží na http://localhost:8000.

Spustenie testov:

```bash
uv run pytest
```

## Základné použitie

1. Otvorte `/register` a vytvorte účet.
2. Prihláste sa na `/login`.
3. Na hlavnej stránke zadajte username príjemcu a sumu v eurách a kliknite na Send.
4. História transakcií sa zobrazuje pod formulárom.

Podrobná technická dokumentácia: `docs/documentation.pdf`.

## Zdroje a použité nástroje

Dokumentácia: 

- https://www.geeksforgeeks.org/python/fastapi-tutorial/
- https://fastapi.tiangolo.com/
- https://docs.sqlalchemy.org

Tutoriály a videá:

- https://youtu.be/SR5NYCdzKkc
- https://youtu.be/0A_GCXBCNUQ
- https://youtu.be/wZGCbNpaJK4
- https://youtu.be/urrfJgHwIJA
- https://youtube.com/playlist?list=PL-osiE80TeTsak-c-QsVeg0YYG_0TeyXI

Dizajn: 

- Figma 
- Písmo: Inter (Google Fonts)

**AI nástroje:** Claude (kontrola kódu, hľadanie chýb, pomoc s frontendom, vysvetlenie pojmov).

**Odkaz na videoprezentáciu:** https://youtu.be/RSUCgKxt-UU