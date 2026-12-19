#!/usr/bin/env python3
# Shadow Tools — all-in-one Termux utility suite
# Python 3.9+; QR codes optionally require: pip install "qrcode[pil]"

import math
import os
import platform
import random
import secrets
import shutil
import socket
import string
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime

APP_NAME = "SHADOW TOOLS"
VERSION = "1.0"
PREFIX = "/"
RUNNING = True
LOG_FILE = os.path.expanduser("~/shadow_tools_network.log")


def clear():
    os.system("clear")


def color(text, code="36"):
    return f"\033[{code}m{text}\033[0m"


def banner():
    print(color(r"""
  _____ _               _               _____           _
 / ____| |             | |             |_   _|         | |
| (___ | |__   __ _  __| | _____      __ | | ___   ___ | |___
 \___ \| '_ \ / _` |/ _` |/ _ \ \ /\ / / | |/ _ \ / _ \| / __|
 ____) | | | | (_| | (_| | (_) \ V  V / _| | (_) | (_) | \__ \
|_____/|_| |_|\__,_|\__,_|\___/ \_/\_/ |_____\___/ \___/|_|___/
""", "96"))
    print(color(f"  {APP_NAME} v{VERSION}  |  Termux Edition", "90"))
    print()


def pause():
    input(color("\nEnter drücken, um fortzufahren ...", "90"))


def menu():
    print(color("VERFÜGBARE BEFEHLE", "96"))
    commands = [
        ("/menu", "Alle Befehle anzeigen"),
        ("/help", "Kurze Hilfe"),
        ("/prefix <zeichen>", "Befehlspräfix ändern (z. B. !prefix !)"),
        ("/password", "Sichere Zufallspasswörter erzeugen"),
        ("/matrix", "Matrix-Regen starten"),
        ("/fakehack", "Harmlosen Hacker-Film-Simulator starten"),
        ("/3D", "3D-Objekt auswählen und animieren"),
        ("/qr", "QR-Code aus Text oder URL erstellen"),
        ("/benchmark", "Kleinen Python-Leistungstest ausführen"),
        ("/logs [datei]", "Logdatei nach Fehlern/Warnungen durchsuchen"),
        ("/watchnet [sekunden]", "Internetverbindung überwachen"),
        ("/about", "Infos zu Shadow Tools"),
        ("/exit", "Shadow Tools beenden"),
    ]
    for command, desc in commands:
        print(f"  {color(command, '92'):<22} {desc}")
    print("\nHinweis: Befehle werden mit dem aktuellen Präfix eingegeben.")


def password_tool():
    print(color("\nSHADOW PASSWORD GENERATOR", "96"))
    try:
        length = int(input("Passwortlänge (8–128): ").strip())
        if not 8 <= length <= 128:
            raise ValueError
    except ValueError:
        print(color("Bitte eine Zahl zwischen 8 und 128 eingeben.", "91"))
        return
    chars = string.ascii_letters + string.digits
    if input("Sonderzeichen verwenden? [J/n]: ").strip().lower() not in ("n", "nein"):
        chars += "!@#$%^&*()-_=+[]{};:,.?"
    amount_text = input("Wie viele Passwörter? [1]: ").strip()
    try:
        amount = int(amount_text or "1")
        if not 1 <= amount <= 20:
            raise ValueError
    except ValueError:
        print(color("Bitte 1 bis 20 eingeben.", "91"))
        return
    print()
    for i in range(amount):
        # secrets.choice uses the operating system's cryptographic randomness.
        print(f"{i + 1:>2}. {color(''.join(secrets.choice(chars) for _ in range(length)), '92')}")
    print(color("Tipp: Passwörter nicht in Chats oder Screenshots teilen.", "90"))


def matrix():
    print(color("Matrix läuft. Mit STRG+C beenden.", "92"))
    # ASCII/Latin symbols only — no Japanese or Chinese characters.
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz@#$%&*+=-<>"
    width = shutil.get_terminal_size((80, 24)).columns
    try:
        while True:
            line = "".join(random.choice(chars + " " * 3) for _ in range(width))
            print(color(line, random.choice(["92", "32", "90"])))
            time.sleep(0.055)
    except KeyboardInterrupt:
        print(color("\\nMatrix beendet.", "90"))

def fakehack():
    print(color("\nSHADOW // SIMULATED CONSOLE", "92"))
    print(color("Nur Animation – keine echten Geräte oder Netzwerke werden angegriffen.", "90"))
    stages = [
        "Initialisiere Film-Hacker-Konsole",
        "Lade erfundene Datensätze",
        "Analysiere fiktive Knoten",
        "Entschlüssele Demo-Paket",
        "Prüfe imaginäre Firewall",
        "Erstelle Abschlussbericht",
    ]
    try:
        for stage in stages:
            print(f"\n{color('[*]', '92')} {stage}")
            for pct in range(0, 101, 10):
                bar = "█" * (pct // 5) + "░" * (20 - pct // 5)
                print(f"\r  [{bar}] {pct:3d}%", end="", flush=True)
                time.sleep(random.uniform(0.025, 0.075))
            print()
        print(color("\n[DEMO] Vorgang abgeschlossen. Es wurden keine externen Systeme kontaktiert.", "92"))
    except KeyboardInterrupt:
        print(color("\nSimulation abgebrochen.", "90"))


def render_object(kind, angle):
    w, h = 58, 22
    buf = [[" " for _ in range(w)] for _ in range(h)]
    zbuf = [[-1e9 for _ in range(w)] for _ in range(h)]
    ca, sa = math.cos(angle), math.sin(angle)
    cb, sb = math.cos(angle * 0.73), math.sin(angle * 0.73)

    def put(x, y, z, ch):
        sx = int(w / 2 + x * 10)
        sy = int(h / 2 - y * 5)
        if 0 <= sx < w and 0 <= sy < h and z > zbuf[sy][sx]:
            zbuf[sy][sx] = z
            buf[sy][sx] = ch

    if kind == "donut":
        for i in range(0, 628, 5):
            u = i / 100
            for j in range(0, 628, 8):
                v = j / 100
                x = (1.25 + 0.52 * math.cos(v)) * math.cos(u)
                y = (1.25 + 0.52 * math.cos(v)) * math.sin(u)
                z = 0.52 * math.sin(v)
                xx = x * ca - z * sa
                zz = x * sa + z * ca
                yy = y * cb - zz * sb
                z2 = y * sb + zz * cb
                light = (math.sin(v) * math.cos(u) + 1) / 2
                put(xx, yy, z2, ".,-~:;=!*#$@"[min(11, int(light * 11))])
    elif kind == "sphere":
        for i in range(0, 628, 5):
            u = i / 100
            for j in range(0, 315, 5):
                v = j / 100
                x = math.sin(v) * math.cos(u)
                y = math.cos(v)
                z = math.sin(v) * math.sin(u)
                xx = x * ca - z * sa
                zz = x * sa + z * ca
                yy = y * cb - zz * sb
                z2 = y * sb + zz * cb
                put(xx * 1.6, yy * 1.6, z2, " .:-=+*#%@"[int((z + 1) * 4.5)])
    elif kind == "cube":
        vertices = [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),
                    (-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]
        edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
        points = []
        for x,y,z in vertices:
            xx, zz = x*ca-z*sa, x*sa+z*ca
            yy, z2 = y*cb-zz*sb, y*sb+zz*cb
            points.append((xx, yy, z2))
        for a,b in edges:
            x1,y1,z1=points[a]; x2,y2,z2=points[b]
            steps=40
            for k in range(steps+1):
                t=k/steps
                put((x1+(x2-x1)*t)*1.5,(y1+(y2-y1)*t)*1.5,z1+(z2-z1)*t,"#")
    elif kind == "wave":
        for x in range(-28, 29):
            for y in range(-10, 11):
                xx=x/10
                yy=y/7
                z=math.sin(xx*2+angle)*math.cos(yy*2-angle)
                put(xx, yy, z, " .:-=+*#@"[int((z+1)*4.4)])
    return "\n".join("".join(row) for row in buf)


def donut():
    objects = [
        ("1", "Donut / Torus", "donut"),
        ("2", "Würfel / Cube", "cube"),
        ("3", "Kugel / Sphere", "sphere"),
        ("4", "Wellenfläche / Wave", "wave"),
    ]
    print(color("\\nSHADOW 3D SHOWCASE", "96"))
    for number, name, _ in objects:
        print(f"  {color(number, '92')}. {name}")
    print(f"  {color('0', '91')}. Zurück")
    choice = input("\\nObjekt auswählen: ").strip()
    if choice == "0":
        return
    selected = next((item for item in objects if item[0] == choice), None)
    if selected is None:
        print(color("Ungültige Auswahl.", "91"))
        return

    kind = selected[2]
    print(color(f"{selected[1]} — STRG+C beendet", "96"))
    try:
        angle = 0.0
        while True:
            frame = render_object(kind, angle)
            print("\\033[H\\033[J", end="")
            print(color(f"SHADOW 3D // {kind.upper()} // Winkel {angle:.1f}", "96"))
            print(frame)
            angle += 0.12
            time.sleep(0.07)
    except KeyboardInterrupt:
        print(color("\\n3D-Animation beendet.", "90"))

def qr_tool():
    print(color("\nSHADOW QR GENERATOR", "96"))
    data = input("Text oder URL: ").strip()
    if not data:
        print(color("Eingabe ist leer.", "91"))
        return
    try:
        import qrcode
    except ImportError:
        print(color('Modul fehlt. Installiere es mit: pip install "qrcode[pil]"', "91"))
        return
    filename = input("Dateiname [shadow_qr.png]: ").strip() or "shadow_qr.png"
    if not filename.lower().endswith(".png"):
        filename += ".png"
    filename = os.path.abspath(os.path.expanduser(filename))
    try:
        img = qrcode.make(data)
        img.save(filename)
        print(color(f"QR-Code gespeichert: {filename}", "92"))
        print("Du kannst ihn z. B. mit dem Android-Dateimanager öffnen.")
    except (OSError, ValueError) as exc:
        print(color(f"Speichern fehlgeschlagen: {exc}", "91"))


def benchmark():
    print(color("\nSHADOW PYTHON BENCHMARK", "96"))
    print("Testet Python-Rechenoperationen; Ergebnis ist kein allgemeiner Handy-Score.")
    rounds = 3
    count = 350_000
    results = []
    for r in range(rounds):
        start = time.perf_counter()
        total = 0
        for i in range(count):
            total += (i * i) % 997
        elapsed = time.perf_counter() - start
        results.append(elapsed)
        print(f"Durchlauf {r + 1}: {elapsed:.3f} s  | Prüfsumme: {total}")
    avg = sum(results) / len(results)
    print(color(f"\nDurchschnitt: {avg:.3f} Sekunden", "92"))
    print("Hinweis: Hintergrund-Apps und Energiesparmodus beeinflussen das Ergebnis.")


def analyze_logs(path):
    path = os.path.expanduser(path)
    if not os.path.isfile(path):
        print(color(f"Datei nicht gefunden: {path}", "91"))
        return
    errors, warnings, total = [], [], 0
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for number, line in enumerate(f, 1):
                total += 1
                low = line.lower()
                if any(word in low for word in ("error", "exception", "fatal", "traceback", "failed")):
                    errors.append((number, line.rstrip()))
                elif any(word in low for word in ("warning", "warn")):
                    warnings.append((number, line.rstrip()))
    except OSError as exc:
        print(color(f"Datei konnte nicht gelesen werden: {exc}", "91"))
        return
    print(color(f"\nLOG ANALYZER // {path}", "96"))
    print(f"Zeilen insgesamt: {total} | Fehler-Treffer: {len(errors)} | Warnungen: {len(warnings)}")
    for title, entries, code in (("FEHLER", errors, "91"), ("WARNUNGEN", warnings, "93")):
        print(color(f"\n{title} (max. 30 angezeigt)", code))
        for number, line in entries[:30]:
            print(f"  L{number}: {line[:240]}")
    if not errors and not warnings:
        print(color("Keine passenden Fehler- oder Warnungsbegriffe gefunden.", "92"))


def internet_ok(host="1.1.1.1", port=53, timeout=3):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def watchnet(interval=5):
    if not 2 <= interval <= 60:
        print(color("Intervall muss zwischen 2 und 60 Sekunden liegen.", "91"))
        return
    print(color(f"\nINTERNET KILL DETECTOR // Intervall {interval}s", "96"))
    print(f"Protokoll: {LOG_FILE}")
    print("Prüft eine TCP-Verbindung zu Cloudflare DNS (1.1.1.1:53). STRG+C beendet.")
    last = None
    try:
        while True:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status = internet_ok()
            label = "ONLINE" if status else "OFFLINE"
            code = "92" if status else "91"
            print(f"{now}  {color(label, code)}")
            if last is not None and status != last:
                event = f"{now}  STATUS CHANGE: {'ONLINE' if status else 'OFFLINE'}\n"
                with open(LOG_FILE, "a", encoding="utf-8") as f:
                    f.write(event)
            last = status
            time.sleep(interval)
    except KeyboardInterrupt:
        print(color("\nÜberwachung beendet.", "90"))


def help_text():
    print("Gib Befehle mit dem aktuellen Präfix ein, z. B. /menu oder /password.")
    print("Parameter kommen hinter den Befehl, z. B. /logs ~/datei.log.")
    print("Mit /prefix ! wird daraus z. B. !menu.")


def execute(line):
    global PREFIX, RUNNING
    line = line.strip()
    if not line:
        return
    if not line.startswith(PREFIX):
        print(color(f"Unbekannter Befehl. Tippe {PREFIX}menu.", "91"))
        return
    parts = line[len(PREFIX):].strip().split(maxsplit=1)
    if not parts:
        return
    command = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""
    if command in ("menu", "commands"):
        menu()
    elif command in ("help", "?"):
        help_text()
    elif command == "prefix":
        new = arg.strip()
        if not new or len(new) > 3 or any(c.isspace() for c in new):
            print(color("Präfix muss aus 1 bis 3 Zeichen ohne Leerzeichen bestehen.", "91"))
        else:
            PREFIX = new
            print(color(f"Präfix geändert: {PREFIX}", "92"))
    elif command in ("password", "pw"):
        password_tool()
    elif command == "matrix":
        matrix()
    elif command in ("fakehack", "hack"):
        fakehack()
    elif command in ("donut", "3d"):
        donut()
    elif command == "qr":
        qr_tool()
    elif command == "benchmark":
        benchmark()
    elif command == "logs":
        analyze_logs(arg or input("Pfad zur Logdatei: ").strip())
    elif command in ("watchnet", "internet"):
        try:
            interval = int(arg) if arg else 5
        except ValueError:
            print(color("Bitte ein Intervall als ganze Zahl angeben.", "91"))
            return
        watchnet(interval)
    elif command == "about":
        print(f"{APP_NAME} v{VERSION} | Python {platform.python_version()} | {platform.system()}")
        print("Lokales Toolset. Führt keine beliebigen Shell-Befehle aus.")
    elif command in ("exit", "quit", "q"):
        RUNNING = False
    else:
        print(color(f"Unbekannter Befehl: {command}. {PREFIX}menu zeigt alle Befehle.", "91"))


def main():
    global RUNNING
    clear()
    banner()
    print("Tippe /menu für alle Funktionen. /exit beendet das Programm.\n")
    while RUNNING:
        try:
            line = input(color(f"Shadow{PREFIX} ", "96"))
            execute(line)
        except (EOFError, KeyboardInterrupt):
            print()
            RUNNING = False
    print(color("Shadow Tools beendet.", "90"))


if __name__ == "__main__":
    main()
