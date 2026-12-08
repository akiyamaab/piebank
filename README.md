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

Banková aplikácia PieBank umožňuje používateľom jednoducho posielať peniaze jeden druhému. Stačí len zadať username príjemcu, uviesť sumu a odoslať, a virtuálne peniaze budú u neho. Nie je potrebné si pamätať čísla účtov a kariet, stačí len username.

### Aktuálna funkcionalita

- Spustenie servera, vytvorenie databázy;
- Vytvorenie používateľského účtu;
  - Účet sa vytvára so začiatočným zostatkom 100 € a je vyjadrený v centoch (10 000)
- Prihlásenie do používateľského účtu.
- Možnosť posielať a prijímať peniaze podľa username príjemcu.
- Ošetrenie chýb pri registrácii (duplicitné meno);
- Ošetrenie chýb pri prevode (nedostatok prostriedkov, neexistujúci príjemca, prevod sám sebe)
- Endpoint 'Môj zostatok' 
- Overenie registračných údajov
- Frontend (registračná stránka, hlavná stránka);
- Testy pre celý backend
- Logovanie
- Databáza transakcií

### Plánovaná funkcionalita

- Možnosť spravovať účet
- Možnosť obnoviť zabudnuté heslo
- Možnosť vyhľadávať ľudí a pridávať ich do zoznamu priateľov

### Použité technologické oblasti

1. **Backend FastAPI:** FastAPI je hlavnou súčasťou projektu a slúži ako server na spracovanie akcií v programe.
2. **Databáza SQLite:** Slúži na ukladanie používateľských účtov a ich bankových účtov, funguje s pomocou frameworku SQLAlchemy.
3. **Frontend HTML:** Používa sa na vytvorenie prehľadného používateľského rozhrania pre používateľov aplikácie, funguje prostredníctvom Jinja2.
4. **Testovanie pytest:** Slúži na automatizované testovanie API aplikácie a je súčasťou GitLab CI pipeline.

## Inštalácia a spustenie
Na spustenie je potrebné:

- Python 3.14+
- uv

Pred spustením:

```bash
uv sync
cp .env.example .env
```

- Hodnotu SECRET_KEY v súbore .env je potrebné nahradiť vlastnou.

Spustenie servera:

```bash
uv run src/piebank/entrypoint.py
```

Spustenie testov:

```bash
uv run pytest
```

## Základné použitie

Používateľ navštívi webovú stránku aplikácie a zaregistruje sa. Po registrácii automaticky získa virtuálny bankový účet. Následne môže posielať peniaze na účty iných používateľov a prijímať peniaze od iných používateľov na svoj účet.

## Zdroje a použité nástroje

https://www.geeksforgeeks.org/python/fastapi-tutorial/
https://youtube.com/playlist?list=PL-osiE80TeTsak-c-QsVeg0YYG_0TeyXI
https://fastapi.tiangolo.com/
https://fastapi.tiangolo.com/advanced/custom-response/
https://youtu.be/SR5NYCdzKkc
https://youtu.be/0A_GCXBCNUQ
https://docs.sqlalchemy.org
https://youtu.be/wZGCbNpaJK4
https://www.figma.com
https://youtu.be/urrfJgHwIJA

Claude - code review