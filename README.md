# Moje IT & Technické Portfolio

Vítejte v mém repozitáři, kde dokumentuji svůj postup při učení se IT, řešení technických problémů a analýze systémů. Tento deník slouží jako ukázka mého strukturovaného přístupu k řešení problémů (troubleshooting).

---

## Případová studie: Diagnostika a výměna brzdových destiček

### 1. Popis problému
* **Symptomy:** Při brzdění se začal ozývat skřípavý kovový zvuk a vizuální kontrola potvrdila vysoké opotřebení brzdových destiček.
* **Cíl:** Výměna brzdových destiček za nové a obnova plné brzdové síly a bezpečnosti vozidla.

### 2. Analýza a příprava
Jak jsem postupoval před samotnou prací:
1. Vyhledal jsem si přesné technické specifikace a schémata brzdového systému pro daný model vozu.
2. Podle VIN kódu jsem objednal správný typ náhradních dílů (destiček) kompatibilních s brzdovými třmeny.
3. Připravil jsem si potřebné nářadí: zvedák, podpěry, klíče na kola, čistič brzd, šroubovák, maziva a francouzský klíč.

### 3. Řešení a implementace (Postup práce)
Krok za krokem, jak výměna probíhala:
* **Krok 1 (Demontáž):** Bezpečné zajištění a zvednutí vozidla. Demontáž kola a následné povolení šroubů brzdového třmenu. Opatrné vyjmutí starých destiček.
* **Krok 2 (Čištění a diagnostika):** Očištění třmenu a vodicích ploch od prachu a rzi pomocí drátěného kartáče a čističe brzd. Kontrola stavu brzdového kotouče a prachovek.
* **Krok 3 (Montáž):** Pomocí nářadí (šroubovák a francouzský klíč) jsem opatrně zatlačil brzdový pístek zpět do třmenu. Montáž nových destiček, promazání vodicích čepů vhodným mazivem a zpětné sestavení třmenu.
* **Krok 4 (Kalibrace a test):** Nasazení kola, spuštění vozu a několikanásobné sešlápnutí brzdového pedálu za stojícího motoru, aby se destičky vymezily vůči kotouči. Následná zkušební jízda nízkou rychlostí pro ověření funkčnosti.

### 4. Výsledek a ponaučení
* Brzdový systém je plně funkční, bez nežádoucích zvuků a s okamžitou odezvou.
* Ověřil jsem si, že dodržení přesného technologického postupu a čistota práce jsou klíčem k bezchybnému výsledku – stejně jako při konfiguraci jakéhokoliv softwaru nebo hardwaru.

---

## Případová studie: Automatizace úklidu složky Downloads v Pythonu

### 1. Popis problému
* **Symptomy:** Složka "Stažené soubory" (Downloads) se neustále přeplňovala instalačními soubory (`.exe`) a staženými obrázky (`.jpg`, `.png`), což vedlo k nepřehlednosti a plýtvání místem na disku.
* **Cíl:** Vytvořit automatizovaný skript, který složku samostatně projde, obrázky roztřídí do speciální podsložky a nepotřebné instalátory bezpečně smaže.

### 2. Analýza a návrh řešení
Rozhodl jsem se využít jazyk **Python** a jeho vestavěné knihovny pro práci s operačním systémem:
* Knihovnu `os` pro procházení složek, ověřování existence cest a mazání souborů.
* Knihovnu `shutil` pro samotné přesouvání souborů z místa na místo.
* Implementoval jsem logické proměnné jako počítadla, aby skript na konci podal přesný report o své aktivitě.

### 3. Logika kódu (Jak to funguje)
1. Skript načte obsah složky pouze jednou, aby šetřil systémové prostředky.
2. Pomocí cyklu `for` bere jeden soubor po druhém.
3. Využívá podmínky (`if` / `elif`) a metodu `.endswith()`. Pokud soubor splňuje podmínku, provede se akce a počítadlo se navýší o 1.
4. Na konci program převede čísla na text (`str()`) a vypíše finální statistiku.

### 4. Výsledek a ponaučení
* Proces, který dříve vyžadoval ruční klikání a mazání, nyní proběhne během jedné vteřiny po spuštění skriptu.
* Naučil jsem se základy práce s proměnnými, podmínkami, cykly a hlavně to, jak propojit kód s reálným souborovým systémem ve Windows.

---
*Tento zápis byl vytvořen jako součást mého praktického studia.*