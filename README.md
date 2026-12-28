# MarauTech IR85

**Pilot TV-B-Gone EU na ATtiny85 · 4 × 940 nm · 3,3 V**

[Instrukcja krok po kroku](https://marautech.github.io/IR85/) · [Program EU](firmware/IR85-EU.zip) · [Druk 3D](case/) · [Jak zgłosić test](#testy)

![IR85 R3 od strony elementów i od spodu](hardware/IR85-R3/preview.png)

IR85 wysyła po kolei 113 kodów zasilania z europejskiej bazy TV-B-Gone. Jeden przycisk uruchamia i zatrzymuje serię. Do budowy potrzebujesz **pilota i jednego programatora**. Osoby z własnym AVR ISP mogą użyć [pliku HEX](firmware/Pilot-8MHz.hex) bez Flash85.

> **Status prototypów** · Sprawdziliśmy cyfrowe pliki produkcyjne. IR85 R3 przeszedł DRC w EasyEDA Pro. Nie potwierdziliśmy działania zmontowanych PCB, zasięgu ani dopasowania obudowy wydrukiem. Zacznij od prototypu. Używaj urządzenia na własnym sprzęcie lub za zgodą właściciela.

## Wybierz płytkę

| Projekt | Wymiary | Kiedy wybrać | Pliki |
|---|---|---|---|
| [IR85 R3](hardware/IR85-R3/) | 40 × 64 mm | Pilot z czterema TSAL6100 i AO3400A | [Gerber](hardware/IR85-R3/Gerber.zip) · [BOM](hardware/IR85-R3/BOM.csv) |
| [Flash85 A](hardware/Flash85-A/) | 48 × 38 mm | ESP32 na sześciu przewodach | [Gerber](hardware/Flash85-A/Gerber.zip) · [BOM](hardware/Flash85-A/BOM.csv) |
| [Flash85 B](hardware/Flash85-B/) | 68 × 50 mm | DevKitC w gniazdach 2 × 19, rozstaw 25,4 mm | [Gerber](hardware/Flash85-B/Gerber.zip) · [BOM](hardware/Flash85-B/BOM.csv) |
| [Flash85 C](hardware/Flash85-C/) | 76 × 54 mm | Wlutowany ESP32-WROOM-32E, USB-B i CH340C | [Gerber](hardware/Flash85-C/Gerber.zip) · [BOM](hardware/Flash85-C/BOM.csv) |

Do producenta wyślij osobny Gerber.zip dla każdej płytki. Dwie warstwy, FR-4, 1,6 mm, miedź 1 oz. W IR85 wykończenie ENIG daje złoty kolor odsłoniętej części logo. W wersji B sprawdź układ pinów i [wydruk 1:1](https://marautech.github.io/IR85/guide/print.html). Źródła PCB są w formacie KiCad, bez osobnego schematu.

## Pierwsze uruchomienie

1. Zmontuj [wybrany Flash85](guide/flash85.txt). Sprawdź zasilanie 3,3 V między pinami 8 i 4 pustej podstawki.
2. Przy odłączonym USB włóż ATtiny85. Użyj [oprogramowania Flash85](firmware/README.md) lub AVR ISP. Projekt zakłada wewnętrzny zegar 8 MHz.
3. Zmontuj [IR85 R3](hardware/IR85-R3/assembly.txt). Zastosuj stabilizowane 3,3 V ±2% o wydajności co najmniej 0,5 A. Nie zasilaj pilota bezpośrednio z USB 5 V ani z pojedynczego ogniwa Li-ion.
4. Odłącz zasilanie przed przełożeniem ATtiny85. Dwa mignięcia D5 sygnalizują start programu. Naciśnij i puść START. Pełna seria zajmuje około 48 s. Nie patrz w emitery IR.
5. Po próbie z własnym telewizorem [wydrukuj obudowę](case/README.md).

## Testy

Uruchom w katalogu repozytorium z Pythonem 3.11.

~~~sh
python checks/verify.py
python -m pip install pyserial==3.5
python checks/host_test.py
~~~

Pierwszy test sprawdza sumy kontrolne Intel HEX, zawartość program.bin, tablicę kodów, obrysy i liczbę wierceń w Gerberach oraz krawędzie siatek STL. Drugi symuluje odpowiedzi ESP32, anulowanie i wykrycie innego modelu. Żaden nie wysyła poleceń do sprzętu.

[Zgłoś wynik w Issues](https://github.com/MarauTech/IR85/issues). Podaj rewizję PCB, model ESP32, napięcie na podstawce i obserwowane zachowanie. Nie publikuj adresów MAC ani danych osobowych.

## Strona projektu

Strona działa bez procesu budowania. Uruchom lokalnie poleceniem `python -m http.server 8000` i otwórz http://localhost:8000. Linki do zweryfikowanych ofert Elecrow konfiguruje się w [assets/shop.js](assets/shop.js).

[Autorzy, źródła i warunki użycia](NOTICE.md)
