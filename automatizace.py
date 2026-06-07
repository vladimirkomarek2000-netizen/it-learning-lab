import os
import shutil

cesta_downloads = "C:/Users/vladi/Downloads"
cesta_obrazky = cesta_downloads + "/Stazene_Obrazky"

if not os.path.exists(cesta_obrazky):
    os.makedirs(cesta_obrazky)

pocet_presunutych = 0  # !!!
pocet_smazanych = 0    # !!!

vsechny_soubory = os.listdir(cesta_downloads)

for soubor in vsechny_soubory:
    odkud = cesta_downloads + "/" + soubor
    
    if soubor.endswith(".jpg") or soubor.endswith(".png") or soubor.endswith(".json"):
        kam = cesta_obrazky + "/" + soubor
        shutil.move(odkud, kam)
        print("Přesunul jsem obrázek: " + soubor)
        pocet_presunutych = pocet_presunutych + 1  # !!! Přičteme 1 k přesunutým

    elif soubor.endswith(".exe"):
        os.remove(odkud)
        print("Smazal jsem nepotřebný instalátor: " + soubor)
        pocet_smazanych = pocet_smazanych + 1      # !!! Přičteme 1 ke smazaným

print("--------------------------------------------------")
print("Celkový úklid složky Downloads je dokončen!")
print("Celkem přesunuto obrázků: " + str(pocet_presunutych))
print("Celkem smazáno .exe souborů: " + str(pocet_smazanych))
