# Obudowa IR85 R3

![Wizualizacja obudowy](../assets/case.png)

[Pobierz podstawę](base.stl) · [Pobierz pokrywę](lid.stl) · [Model parametryczny](build.py)

Dwie części o obrysie 45,2 × 69,2 mm i wysokości po złożeniu 23,5 mm. Obudowa jest przeznaczona do laminatu 40 × 64 × 1,6 mm. Z tyłu wychodzą dwa przewody. W środku nie ma miejsca na baterię ani wysokie wtyki Dupont.

| Parametr | Wartość projektowa |
|---|---|
| Luz wokół laminatu | 0,6 mm na stronę |
| Wysokość słupków od spodu | 6 mm |
| Oś LED względem górnej powierzchni laminatu | 4,4 mm |
| Otwory IR | 4 × Ø6,5 mm |
| SW1 | 6 × 6 mm, wysokość całkowita 16 mm od PCB |
| C2 | Ø6,3 mm, wysokość do 13 mm |
| Otwór sygnalizacji | Ø6,3 mm, ustaw D5 przy pokrywie |
| Mocowanie | 4 wkręty do tworzywa 2,5 × 20 mm, łeb do Ø5 mm |
| Otwór prowadzący | Ø2,05 mm, sprawdź na próbce materiału |

1. Drukuj w mm, bez skalowania. Pokrywa leży zewnętrzną stroną na stole. Zacznij od PLA lub PETG, dyszy 0,4 mm, warstwy 0,2 mm i trzech obrysów. Obejrzyj mostki i grawer w slicerze.
2. Przed lutowaniem przymierz diody do połówek obudowy. Przewody zasilania przylutuj nisko do J1. Dodaj odciążenie przewodów wewnątrz. Sprawdź polaryzację.
3. Ułóż PCB na słupkach, zgraj osie emiterów i otwory, sprawdź prześwit pod pokrywą. Dokręcaj naprzemiennie, bez użycia siły. Jeżeli przycisk się zacina lub pokrywa naciska na element, przerwij montaż i skoryguj model.
4. Wydruk próbny jest konieczny przed serią. Weryfikacja cyfrowa objęła bryły i położenie laminatu. Tolerancje obudów elementów, połączeń lutowanych i drukarki mogą wymagać korekt.

Do regeneracji STL w osobnym środowisku Python 3.11 zainstaluj manifold3d==4.0.0, numpy==2.4.6 oraz trimesh==5.2.6. Uruchom python case/build.py. Skrypt zapisuje oba STL obok swojego pliku.
