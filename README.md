# WARDROBE SYSTEEM

## 1. Bedoeling is van de applicatie
Wardrobe is een applicatie waarmee gebruikers hun kleding en outfits digitaal kunnen beheren.
Het doel van deze applicatie is om het gemakkelijker te maken om kleding te kiezen. 
In plaats van elke ochtend in de kast te zoeken, kan de gebruiker eenvoudig bekijken welke kleding beschikbaar zijn.
De applicatie houdt ook bij welke kledingstukken gewassen zijn en welke nog gewassen moeten worden.
Daarnaast kunnen gebruikers outfits opslaan, opzoeken en bewerken.


## 2. Functionaliteiten
De applicatie heeft een interactief terminalmenu.

### Kleding beheren

De gebruiker kan:

    1. Nieuwe kledingstukken toevoegen.
    2. Alle kledingstukken bekijken.
    3. Kledingstukken zoeken op naam.
    4. Kledinggegevens aanpassen.
    5. Kledingstukken verwijderen.
    6. Kledingstukken als gewassen markeren.
    7. Alle gewassen kledingstukken bekijken.
    8. Alle vuile kledingstukken bekijken.

### Outfits beheren

De gebruiker kan:

    9. Nieuwe outfits toevoegen.
    10. Alle outfits bekijken.
    11. Outfits zoeken op naam.
    12. Outfitgegevens aanpassen.
    13. Outfits verwijderen.
    14. Een willekeurige opgeslagen outfit opvragen.

Een outfit bestaat momenteel uit een naam en een gelegenheid.

### Rapportering

    15. De kledinggegevens exporteren naar een CSV-bestand.

Het bestand heet `wardrobe_report.csv`.

Het CSV-bestand bevat:
- ID
- Name
- Type
- Season
- Washed

Het bestand kan geopend worden met Microsoft Excel.

## 3. Applicatie uitvoeren

1. Download of clone de GitHub-repository.
2. Open de projectmap in een terminal.
3. Maak een virtuele omgeving aan:

```bash
python -m venv venv
```

4. Activeer de virtuele omgeving (Windows):

```powershell
.\venv\Scripts\Activate.ps1
```

5. Installeer de benodigde packages:

```bash
pip install -r requirements.txt
```

6. Maak `settings.py` aan op basis van `settings.example.py`.
7. Start de applicatie:

```bash
python main.py
```


## 4. Instellingenbestand

De locatie van de database wordt bewaard in `settings.py`.

Dit bestand staat niet op GitHub.

Gebruik `settings.example.py` als voorbeeld.

Inhoud:

```python
DB_PATH = "wardrobe.db"
```

De database `wardrobe.db` bevindt zich in de hoofdmap van het project.


## 5. Databasestructuur

De applicatie gebruikt SQLite met twee tabellen.

**clothes**
- id
- name
- type_clothes
- season
- washed

Hierbij betekent `washed = 1` gewassen en `washed = 0` niet gewassen.

**outfits**
- id
- name
- occasion

De repository bevat een voorbeelddatabase `wardrobe.db` met voorbeeldgegevens.
