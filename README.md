[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/Vw88LApY)
# Analýza GPS dat z běhu

Cílem je vytvořit program v souboru `gps_run.py`, který bude analyzovat GPS data zaznamenaná během běhu — podobně jako to dělají sportovní aplikace na hodinkách nebo mobilu.

GPS přijímač zaznamenává polohu běžce v pravidelných intervalech. Každý záznam obsahuje časovou značku a zeměpisné souřadnice (šířku a délku). Z těchto dat lze spočítat celkovou vzdálenost, průměrnou rychlost, maximální rychlost a další statistiky, které běžci pomáhají sledovat svůj výkon.

V souboru `gps_run.py` je už připravená funkce `haversine(lat1, lon1, lat2, lon2)`, která vrací vzdálenost dvou GPS bodů v metrech (se započítáním zakřivení země). Díky ní můžeš přímo počítat celkovou vzdálenost i maximální rychlost bez doplňování další geometrie v zadání.

### Formát dat

Data jsou uložena v CSV souboru s hlavičkou `time_s,latitude,longitude` (viz `data/run_0.csv`):

```
time_s,latitude,longitude
0,50.08000,14.42000
5,50.08010,14.42020
10,50.08020,14.42040
```

Každý řádek obsahuje čas od startu v sekundách, zeměpisnou šířku a zeměpisnou délku.

### Formát načtených dat

Vstupní data se budou načítat do seznamu trojic:

```python
data_example = [(0, 50.08000, 14.42000), (5, 50.08010, 14.42020), ...]
```

Každá trojice tedy představuje jeden zaznamenaný bod běhu:

* čas od startu v sekundách,
* zeměpisnou šířku,
* zeměpisnou délku.

V dalších funkcích budeš pracovat právě s tímto seznamem.

### Předpoklady pro řešení

V testech můžeš předpokládat, že:

* CSV soubor má správný formát a obsahuje alespoň dva záznamy,
* časové značky jsou seřazené vzestupně,
* rozdíl času mezi dvěma po sobě jdoucími body je vždy kladný.

### Rychlost

Rychlost se počítá v km/h:

$$v = \frac{vzdalenost\_km}{cas\_h} = \frac{vzdalenost\_m / 1000}{cas\_s / 3600}$$

---

## Úkol 1 – načtení dat

Načti GPS data z CSV souboru do seznamu, kde každý bod reprezentuj trojicí `(čas, šířka, délka)`, aby s nimi bylo možné v dalších funkcích pohodlně pracovat.

* Vytvoř funkci `read_run_data()`.

* Funkce bude mít jeden vstupní parametr:
    * cesta k souboru (str).

* Funkce bude vracet jednu hodnotu:
    * seznam trojic (list of tuples of float).

Výsledkem má být seznam bodů běhu ve stejném pořadí, v jakém jsou uvedené v souboru.

---

## Úkol 2 – celková vzdálenost

Spočítej celkovou vzdálenost trasy v metrech jako součet vzdáleností mezi po sobě jdoucími body. Použij funkci `haversine()`.

* Vytvoř funkci `get_total_distance()`.

* Funkce bude mít jeden vstupní parametr:
    * seznam dat (list of tuples).

* Funkce bude vracet jeden argument:
    * celková vzdálenost v metrech (float).

---

## Úkol 3 – celkový čas

Spočítej celkový čas běhu v sekundách.

* Vytvoř funkci `get_total_time()`.

* Funkce bude mít jeden vstupní parametr:
    * seznam dat (list of tuples).

* Funkce bude vracet jednu hodnotu:
    * celkový čas v sekundách (float).

---

## Úkol 4 – průměrná rychlost

Vypočítej průměrnou rychlost v km/h z celkové vzdálenosti (v metrech) a celkového času (v sekundách).
Při výpočtu tedy správně převeď metry na kilometry a sekundy na hodiny.

* Vytvoř funkci `get_average_speed()`.

* Funkce bude mít dva vstupní parametry:
    * celková vzdálenost v metrech (float),
    * celkový čas v sekundách (float).

* Funkce bude vracet jednu hodnotu:
    * průměrná rychlost v km/h (float).

---

## Úkol 5 – maximální rychlost

Najdi maximální rychlost v km/h mezi dvěma po sobě jdoucími GPS body. Na rozdíl od průměrné rychlosti, která popisuje 
celý běh, tato hodnota zachycuje nejrychlejší zaznamenaný úsek trasy. Funkce tedy posuzuje každý úsek mezi dvěma 
sousedními body samostatně, pro každý z nich určí rychlost a vrátí nejvyšší nalezenou hodnotu.

* Vytvoř funkci `get_max_speed()`.

* Funkce bude mít jeden vstupní parametr:
    * seznam dat (list of tuples).

* Funkce bude vracet jednu hodnotu:
    * maximální rychlost v km/h (float).

---

## Úkol 6 – hlavní funkce

Tato funkce představuje jednoduchý hlavní scénář použití celého programu: zajistí načtení dat, výpočet statistik i jejich vypsání uživateli.

Vytvoř funkci `main()`.

* Funkce bude mít jeden vstupní parametr:
    * cesta k souboru (str).

* Funkce nebude vracet žádnou hodnotu.

Postup má být následující:

1. Načti GPS data ze souboru pomocí `read_run_data()`.
2. Spočítej celkovou vzdálenost pomocí `get_total_distance()`.
3. Spočítej celkový čas pomocí `get_total_time()`.
4. Spočítej průměrnou rychlost pomocí `get_average_speed()`.
5. Spočítej maximální rychlost pomocí `get_max_speed()`.
6. Vypíš výsledky v předepsaném formátu a jednotkách (vzdálenost v km, čas v min:s, rychlosti v km/h).

### Přesný formát výpisu

```text
GPS soubor: <cesta_k_souboru>
Celková vzdálenost: <vzdalenost_km> km
Celkový čas: <minuty>:<sekundy>
Průměrná rychlost: <rychlost> km/h
Maximální rychlost: <rychlost> km/h
```

Pro kontrolu v testech používej zaokrouhlení na tři desetinná místa u vzdálenosti a rychlostí.
Čas vypisuj jako `minuty:sekundy`, přičemž sekundy doplň na dvě cifry zleva nulou.
V Pythonu můžeš pro sekundy použít například formátování `f"{sekundy:02d}"`.

To znamená například:

* `3.427 km`
* `8.915 km/h`
* `12:07`

---

### Příkazy pro git
1. Přidat soubor:
   ```commandline
   git add gps_run.py
   ```
2. Vytvořit commit:
   ```commandline
   git commit -m "Commit message"
   ```
3. Odeslat na GitHub:
   ```commandline
   git push origin main
   ```

### Příkazy pro pytest
* Instalace:
  ```commandline
  uv sync
  ```
* Spuštění všech testů:
  ```commandline
  uv run pytest -v
  ```
* Spuštění konkrétního souboru s testy:
  ```commandline
  uv run pytest tests/name_of_the_test_file.py
  ```

---

## Poznámka k funkci `haversine()`

Funkce `haversine()` počítá vzdálenost mezi dvěma GPS body na povrchu Země.
Používá Haversinův vzorec, protože souřadnice latitude/longitude neleží v rovině a
prostá eukleidovská vzdálenost by na delších úsecích dávala chybu.

Použitý vztah je:

$$d = 2R \cdot \arcsin\left(\sqrt{\sin^2\left(\frac{\Delta\varphi}{2}\right) + \cos(\varphi_1)\cos(\varphi_2)\sin^2\left(\frac{\Delta\lambda}{2}\right)}\right)$$

Kde $R$ je poloměr Země, $\varphi$ je zeměpisná šířka, $\lambda$ je zeměpisná délka a $\Delta$ značí rozdíl mezi dvěma body. Díky tomu funkce vrací délku oblouku po povrchu Země, ne přímou vzdálenost v rovině.
