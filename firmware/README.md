# Program EU i Flash85

[Pobierz kompletny pakiet](IR85-EU.zip) i rozpakuj. Program jest przeznaczony dla klasycznego ESP32 i ATtiny85 DIP-8 z wewnętrznym zegarem 8 MHz. Nie używaj ESP32-C3, S2 ani S3.

### Windows

W folderze z program.py uruchom w terminalu

~~~bat
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

Po sprawdzeniu napięcia zasilania i włożeniu układu przy odłączonym USB wybierz Wgraj-A-B.cmd dla wersji przewodowej lub DevKit. Wgraj-C.cmd jest przeznaczony dla wersji WROOM z ręcznym sterowaniem BOOT i EN. Trzymaj BOOT, naciśnij i zwolnij EN, puść BOOT. Powtórz po identyfikacji ESP32, gdy poprosi o to terminal.

Skrypt pyta o COM i wymaga wpisania TAK. Sprawdź wybrany port. Po potwierdzeniu programator może skasować obsługiwaną starszą wersję i zapisać pilot EU. Sprawdza sygnaturę ATtiny85, blokady, low fuse 0x62, zgodność flash i w odpowiednich przypadkach pusty EEPROM. Nie wyjmuje się układu pod napięciem.

### Co jest w pakiecie

- Pilot-8MHz.hex jest obrazem AVR dla zewnętrznego programatora ISP. Źródła to remote.c, main.h i WORLDcodes.c.
- program.bin jest programem ISP wykonywanym z RAM ESP32. Zawiera kopię obrazu AVR w tablicy tv ze źródła program.c. Zmiana samego HEX nie aktualizuje tej tablicy. Nie jest to uniwersalny flasher.
- program.py obsługuje esptool 5 i pyserial. Nie zapisuje programu w pamięci flash ESP32. Wynik lokalny trafia do program-wynik.txt. Nie udostępniaj surowego logu z identyfikatorami.
- isp.ld to skrypt linkera dla klasycznego ESP32. Do zbudowania mostka potrzebny jest również skrypt esp32.rom.ld z ESP-IDF oraz kompilator Xtensa.

### Kompilacja samego pilota

~~~sh
avr-gcc -mmcu=attiny85 -Os -std=gnu99 -DF_CPU=8000000UL -DEU_CODES -DNA_CODES -ffunction-sections -fdata-sections -Wl,--gc-sections remote.c WORLDcodes.c -o pilot.elf
avr-objcopy -O ihex -R .eeprom pilot.elf custom.hex
~~~

Tablica EU korzysta także z części definicji NA. Przy innym kompilatorze adresy we flash mogą ulec zmianie. Test w checks/verify.py odnosi się do dostarczonego obrazu.

[Autorzy i licencja](https://github.com/MarauTech/IR85/blob/main/NOTICE.md)
