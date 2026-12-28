import hashlib, subprocess, time, sys, re
from pathlib import Path
import serial
from serial.tools import list_ports

root = Path(__file__).resolve().parent
tool = Path.home()/".platformio/packages/tool-esptool/esptool.exe"
esptool = [str(tool)] if tool.is_file() else [sys.executable, "-m", "esptool"]
image = root/"program.bin"
def stop(msg):
    print(msg)
    raise SystemExit(1)

def main():
    if hashlib.sha256(image.read_bytes()).hexdigest() != "103603f3b7e95d142417a8e3c9fd8043e81f696f05bc3b820b7713b09aa2bb2c":
        stop("Brak esptool lub uszkodzony plik program.bin.")
    ports = [p for p in list_ports.comports() if p.vid is not None]
    if not ports:
        stop("Brak portu USB. Podlacz ESP32 kablem do transmisji danych i uruchom START ponownie.")
    for p in ports: print(p.device, p.description)
    if len(sys.argv)!=2 or sys.argv[1] not in ("AB","C"): stop("Uzyj pliku CMD dla swojej wersji PCB.")
    manual=sys.argv[1]=="C"
    name=input("Wpisz port swojego ESP32 (np. COM5) lub Enter, aby anulowac: ").strip().upper()
    if name not in [p.device.upper() for p in ports]:stop("Anulowano.")
    if manual:
        print("Wcisnij i trzymaj BOOT, nacisnij i zwolnij EN, zwolnij BOOT.")
    if input("Zapis pilota EU w ATtiny85 na "+name+". Wpisz TAK, aby kontynuowac: ").strip().upper()!="TAK":stop("Anulowano.")
    before="no-reset" if manual else "default-reset"
    args=[*esptool,"--port",name,"--before",before,"--no-stub","--after","no-reset-stub"]
    print("Sprawdzam model ESP32. Jesli polaczenie nie dziala, przytrzymaj BOOT podczas laczenia.")
    check = subprocess.run(args+["chip-id"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=35)
    msg = check.stdout.decode(errors="replace")
    print(msg)
    if check.returncode or not re.search(r"Chip (?:type:|is)\s*ESP32(?:[ (]|-(?:D0WD|D2WD|PICO|U4WD|S0WD))", msg):
        stop("Nie potwierdzono klasycznego ESP32. Nie wgrano programu.")
    if manual:
        input("Powtorz BOOT + EN jak powyzej. Po zwolnieniu przyciskow nacisnij Enter.")
    print("Uruchamiam programator w RAM. Poczekaj na wynik.")
    result = subprocess.run([*esptool,"--chip","esp32","--port",name,"--before",before,"--after","no-reset-stub","--no-stub","load-ram",str(image)],timeout=35)
    if result.returncode: stop("Blad ladowania RAM. Sprawdz USB i przycisk BOOT.")
    with serial.Serial(port=None,baudrate=115200,timeout=.4) as s:
        s.dtr = s.rts = False
        s.port = name
        s.open()
        end = time.monotonic()+65
        while time.monotonic()<end:
            m=re.fullmatch(rb"TINY85=([0-4])",s.readline(128).strip())
            if m:
                code=int(m[1])
                print(["OK - zapisano i sprawdzono TV-B-Gone EU, 113 kodow.",
                       "Brak odpowiedzi ATtiny85. Sprawdz orientacje U1 i polaczenia ISP. Bez zapisu.",
                       "Inny program, EEPROM, blokada lub inny zegar. Bez zapisu.",
                       "Nie udalo sie potwierdzic zapisu. Sprawdz zasilanie i przewody.",
                       "OK - TV-B-Gone EU jest juz w pamieci."][code])
                return 0 if code in (0,4) else 1
    stop("Brak wyniku z RAM. Zapis niepotwierdzony. Nie odlaczaj podczas zapisu.")
if __name__=="__main__":
    log = (root/"program-wynik.txt").open("w",encoding="utf-8")
    class Tee:
        def write(self,t):
            log.write(t)
            log.flush()
            return sys.__stdout__.write(t)
        def flush(self): sys.__stdout__.flush()
    sys.stdout=Tee()
    try: sys.exit(main())
    except (OSError,subprocess.TimeoutExpired) as e: stop("Blad USB lub pliku: "+str(e))


