#!/usr/bin/env python3
# Shadow Tools — all-in-one Termux utility suite
# Python 3.9+; QR codes optionally require: pip install "qrcode[pil]"

import ast
import gzip
import json
import math
import os
import platform
import random
import secrets
import shlex
import shutil
import socket
import string
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime

APP_NAME = "SHADOW TOOLS"
VERSION = "2.0"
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
        ("/device", "Geräteinformationen"),
        ("/storage", "Speicherplatz anzeigen"),
        ("/battery", "Akkuinformationen"),
        ("/processes", "Laufende Prozesse"),
        ("/sysinfo", "Systeminformationen"),
        ("/ip", "IP-Adressen anzeigen"),
        ("/dns <domain>", "DNS-Abfrage"),
        ("/ping <host>", "Verbindung testen"),
        ("/speed", "Internetgeschwindigkeit testen"),
        ("/calc <rechnung>", "Taschenrechner"),
        ("/convert <wert> <einheit>", "Einheiten umrechnen"),
        ("/hash <text>", "SHA-256 Hash erzeugen"),
        ("/base64 <text>", "Base64 kodieren/dekodieren"),
        ("/timestamp [wert]", "Zeitstempel umrechnen"),
        ("/ascii <text>", "ASCII-Art"),
        ("/Videos", "Registrierte Videos anzeigen"),
        ("/Video [nummer]", "Video auswählen und abspielen"),
        ("/Video-Add <datei>", "Neues Video hinzufügen"),
        ("/Video-Del <nummer>", "Video löschen"),
        ("/color", "ANSI-Farben anzeigen"),
        ("/stopwatch", "Stoppuhr"),
        ("/timer <sekunden>", "Countdown"),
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
    elif kind == "maxwell":
        # SHADOW_MAXWELL_3D
        def cat_point(x, y, z, ch):
            # Nur horizontale Drehung um die senkrechte Katzenachse
            xr = x * ca + z * sa
            zr = -x * sa + z * ca
            put(xr * 1.12, y * 1.12, zr, ch)

        def ellipsoid(cx, cy, cz, rx, ry, rz, chars):
            for lat in range(0, 181, 5):
                v = math.radians(lat)
                for lon in range(0, 360, 5):
                    u = math.radians(lon)
                    x = cx + rx * math.sin(v) * math.cos(u)
                    y = cy + ry * math.cos(v)
                    z = cz + rz * math.sin(v) * math.sin(u)
                    shade = (math.sin(v) * math.cos(u) + 1) / 2
                    ch = chars[min(len(chars) - 1, int(shade * len(chars)))]
                    cat_point(x, y, z, ch)

        # Körper und Kopf
        ellipsoid(-0.18, -0.02, 0, 0.95, 0.48, 0.43, " .:-=+*#%@")
        ellipsoid(0.70, 0.35, 0.02, 0.48, 0.43, 0.40, " .:-=+*#%@")

        # Vier Beine
        for x in (-0.72, 0.30):
            for z in (-0.25, 0.25):
                ellipsoid(x, -0.48, z, 0.16, 0.36, 0.15, " .:-=+*#")

        # Dreieckige Ohren
        for side in (-1, 1):
            center = 0.70 + side * 0.29
            for row in range(12):
                y = 0.68 + row * 0.045
                half = (row + 1) * 0.018
                for step in range(9):
                    x = center - half + step * half / 4
                    cat_point(x, y, 0.27, "#")

        # Augen, Nase und Schnauze
        cat_point(0.52, 0.42, 0.39, "o")
        cat_point(0.87, 0.42, 0.39, "o")
        cat_point(0.70, 0.22, 0.43, "*")
        cat_point(0.62, 0.16, 0.40, ".")
        cat_point(0.78, 0.16, 0.40, ".")

        # Gebogener Schwanz
        for k in range(45):
            t = k / 44
            x = -1.0 - 0.65 * math.sin(t * math.pi / 1.7)
            y = -0.05 + 0.85 * t
            z = 0.08 + 0.12 * math.sin(t * math.pi)
            cat_point(x, y, z, "~")

    elif kind == "wave":
        for x in range(-28, 29):
            for y in range(-10, 11):
                xx=x/10
                yy=y/7
                z=math.sin(xx*2+angle)*math.cos(yy*2-angle)
                put(xx, yy, z, " .:-=+*#@"[int((z+1)*4.4)])
    return "\n".join("".join(row) for row in buf)



# SHADOW_3D_CLASSICS


def dvd_bounce():
    width, height = shutil.get_terminal_size((80, 24))
    width, height = max(24, width - 1), max(8, height - 3)
    logo = ["  ____  ", " |DVD | ", " |____| ", " VIDEO  "]
    lw, lh = max(map(len, logo)), len(logo)
    x, y = 0.0, 0.0
    dx, dy = 1.0, 1.0
    colors = ["91", "93", "92", "96", "94", "95"]
    color_index = 0
    print(color("DVD SCREENSAVER // STRG+C beendet", "96"))
    try:
        while True:
            max_x, max_y = max(0, width - lw), max(0, height - lh)
            screen = [[" " for _ in range(width)] for _ in range(height)]
            for j, line in enumerate(logo):
                for i, ch in enumerate(line):
                    screen[int(y) + j][int(x) + i] = ch
            print("\033[H\033[2J", end="")
            print(color("SHADOW 3D // DVD", "96"))
            print(color("\n".join("".join(row) for row in screen), colors[color_index]), flush=True)
            nx, ny = x + dx, y + dy
            bounced = False
            if nx < 0 or nx > max_x:
                dx *= -1
                nx = max(0, min(max_x, x + dx))
                bounced = True
            if ny < 0 or ny > max_y:
                dy *= -1
                ny = max(0, min(max_y, y + dy))
                bounced = True
            if bounced:
                color_index = (color_index + 1) % len(colors)
            x, y = nx, ny
            time.sleep(0.035)
    except KeyboardInterrupt:
        print(color("\nDVD-Animation beendet.", "90"))


def fake_windows_crash():
    blue = "\033[44;97m"
    reset = "\033[0m"
    width, height = shutil.get_terminal_size((80, 24))
    width, height = max(30, width), max(12, height)
    try:
        for phase in range(3):
            print("\033[H\033[2J", end="")
            print(blue)
            if phase == 0:
                print("\n\n\n")
                print("   :( ")
                print("\n   Auf deinem PC ist ein Problem aufgetreten.")
                print("   Es werden einige Fehlerinformationen gesammelt.")
                print()
                for pct in range(0, 101, 5):
                    print(f"\r   {pct}% abgeschlossen", end="", flush=True)
                    time.sleep(0.12)
            elif phase == 1:
                print("\n\n")
                print("   SHADOW // SYSTEM DIAGNOSTICS")
                print()
                print("   STOP CODE: CRITICAL_PROCESS_DIED")
                print("   WHAT FAILED: shadow_demo.sys")
                print()
                print("   Diagnosedaten werden vorbereitet ...")
                for pct in range(0, 101, 4):
                    bar = "#" * (pct // 4) + "-" * (25 - pct // 4)
                    print(f"\r   [{bar}] {pct:3d}%", end="", flush=True)
                    time.sleep(0.08)
            else:
                print("\n\n\n")
                print("   SHADOW SYSTEM")
                print()
                print("   Automatischer Neustart wird vorbereitet.")
                for dots in range(4):
                    print("\r   Neustart" + "." * dots + "   ", end="", flush=True)
                    time.sleep(0.6)
            time.sleep(1)
        print(reset + "\033[H\033[2J", end="")
        print(color("SHADOW // SYSTEM WIEDERHERGESTELLT", "92"))
        print("Das war nur eine Simulation. Android wurde nicht verändert.")
    except KeyboardInterrupt:
        print(reset + color("\nSimulation abgebrochen.", "90"))



def among_us_sprite(step):
    width, height = 24, 25
    grid = [[" " for _ in range(width)] for _ in range(height)]

    def rounded_rect(x1, y1, x2, y2, radius, fill):
        def paint(xa, ya, xb, yb, rad, pixel):
            rad = max(1, rad)
            for py in range(ya, yb + 1):
                for px in range(xa, xb + 1):
                    cx = min(max(px, xa + rad), xb - rad)
                    cy = min(max(py, ya + rad), yb - rad)
                    if (px - cx) ** 2 + (py - cy) ** 2 <= rad ** 2:
                        grid[py][px] = pixel

        paint(x1, y1, x2, y2, radius, "O")
        if x2 - x1 > 2 and y2 - y1 > 2:
            paint(x1 + 1, y1 + 1, x2 - 1, y2 - 1,
                  max(1, radius - 1), fill)

    # Rucksack
    rounded_rect(3, 8, 8, 16, 2, "D")

    # Getrennte Stiefel mit kleiner Gehbewegung
    stride = step % 2
    rounded_rect(8 + stride, 16, 13 + stride, 24, 2, "R")
    rounded_rect(15 - stride, 16, 20 - stride, 24, 2, "R")

    # Hoher, zusammenhängender Raumanzug
    rounded_rect(7, 1, 20, 19, 6, "R")

    # Schatten an der rechten Seite
    for y in range(11, 18):
        for x in (18, 19):
            if grid[y][x] == "R":
                grid[y][x] = "D"

    # Breites Visier mit Glanzreflex
    rounded_rect(11, 5, 21, 10, 3, "C")
    for y, x1, x2 in ((6, 13, 17), (7, 13, 16), (8, 14, 16)):
        for x in range(x1, x2 + 1):
            grid[y][x] = "L"
    # Gebogener weißer Lichtreflex oben links auf dem Visier
    for y, x1, x2 in ((6, 13, 14), (7, 12, 13), (8, 12, 12)):
        for x in range(x1, x2 + 1):
            grid[y][x] = "W"

    return ["".join(row) for row in grid]


def among_us():
    width, height = shutil.get_terminal_size((80, 24))
    canvas_w = max(12, (width - 1) // 2)
    canvas_h = max(8, height - 3)

    palette = {
        "O": "\033[40m",
        "R": "\033[101m",
        "D": "\033[41m",
        "C": "\033[46m",
        "L": "\033[106m",
        "W": "\033[107m",
        "S": "\033[103m",
        "X": "\033[101;97m",
    }
    reset = "\033[0m"
    tick = 0
    sprite_w = len(among_us_sprite(0)[0])
    x = -sprite_w
    stopped = False
    pause_ticks = 0
    stop_at = max(0, canvas_w // 2 - sprite_w // 2)

    print(color("AMONG US // IMPOSTOR MOMENT // STRG+C beendet", "96"))
    try:
        while True:
            if not stopped and pause_ticks == 0 and x >= stop_at:
                stopped = True
                pause_ticks = 20

            sprite = [list(row) for row in among_us_sprite(tick // 4)]

            # Reflex blitzt beim Anhalten kurz heller auf.
            # Der Glanz bleibt vollständig innerhalb der Glasfläche.
            if pause_ticks > 0 and tick % 6 in (0, 1, 2):
                for sx, sy in ((15, 6), (14, 7), (13, 8)):
                    sprite[sy][sx] = "W"

            sprite = ["".join(row) for row in sprite]
            sprite_h = len(sprite)
            y = max(0, (canvas_h - sprite_h) // 2)
            screen = [[" " for _ in range(canvas_w)] for _ in range(canvas_h)]

            for sy, line in enumerate(sprite):
                for sx, pixel in enumerate(line):
                    px, py = x + sx, y + sy
                    if pixel != " " and 0 <= px < canvas_w and 0 <= py < canvas_h:
                        screen[py][px] = pixel

            print("\033[H\033[2J", end="")
            if pause_ticks > 0:
                print(color("SHADOW 3D // IMPOSTOR?", "91"))
            else:
                print(color("SHADOW 3D // AMONG US", "96"))

            for row in screen:
                output = []
                for pixel in row:
                    if pixel in palette:
                        output.append(palette[pixel] + "  " + reset)
                    else:
                        output.append("  ")
                print("".join(output))

            if pause_ticks > 0:
                pause_ticks -= 1
            else:
                x += 1

            if x > canvas_w:
                x = -sprite_w
                stopped = False
                pause_ticks = 0

            tick += 1
            time.sleep(0.10)

    except KeyboardInterrupt:
        print(color("\nCrewmate-Animation beendet.", "90"))

def nyan_cat():
    # Pop-Tart-Katze mit Regenbogenspur und animierten Beinen.
    frames = [
        [" /\\_/\\\\ ", "| o o | ", "|  ^  | ", " \\___/  "],
        [" /\\_/\\\\ ", "| o o | ", "|  ^  | ", " \\___/  "],
    ]
    width, height = shutil.get_terminal_size((80, 24))
    width, height = max(24, width - 1), max(10, height - 3)
    x, tick = -12, 0
    rainbow = ["91", "93", "92", "96", "94", "95"]
    print(color("NYAN CAT // STRG+C beendet", "96"))
    try:
        while True:
            frame = frames[tick % 2]
            # Pop-Tart-Körper und Katze zusammen
            sprite = [
                "  ___________  " + frame[0],
                " /           \\ " + frame[1],
                "|  *  *  *   | " + frame[2],
                " \\___________/ " + frame[3],
                "   /  \\  /  \\   ",
            ]
            y = max(0, height // 2 - len(sprite) // 2)
            screen = [[" " for _ in range(width)] for _ in range(height)]
            # Regenbogen läuft hinter der Katze her.
            for j in range(6):
                row = y + j // 2
                if 0 <= row < height:
                    for k in range(max(0, x - 25), min(width, x)):
                        screen[row][k] = "="
            for j, line in enumerate(sprite):
                for i, ch in enumerate(line):
                    px, py = x + i, y + j
                    if 0 <= px < width and 0 <= py < height:
                        screen[py][px] = ch
            print("\033[H\033[2J", end="")
            print(color("SHADOW 3D // NYAN CAT", "96"))
            for j, row in enumerate(screen):
                print(color("".join(row), rainbow[(j + tick // 2) % len(rainbow)]))
            print(flush=True)
            x += 1
            if x > width:
                x = -max(map(len, sprite))
            tick += 1
            time.sleep(0.10)
    except KeyboardInterrupt:
        print(color("\nNyan Cat beendet.", "90"))


def donut():
    objects = [
        ("1", "Donut / Torus", "donut"),
        ("2", "Würfel / Cube", "cube"),
        ("3", "Kugel / Sphere", "sphere"),
        ("4", "Wellenfläche / Wave", "wave"),
        ("5", "Maxwell the Cat // Endlossound", "maxwell"),
        ("6", "Rick Roll // ASCII-Cache mit Sound", "rickroll_cached"),
        ("7", "DVD-Logo // Screensaver", "dvd"),
        ("8", "Fake Windows-Absturz", "fakewindows"),
        ("9", "Among Us // Crewmate", "amongus"),
        ("10", "Nyan Cat // Regenbogen", "nyan"),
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
    if kind == "rickroll_cached":
        rickroll_cached_3d()
        return
    classic_effects = {
        "dvd": dvd_bounce,
        "fakewindows": fake_windows_crash,
        "amongus": among_us,
        "nyan": nyan_cat,
    }
    if kind in classic_effects:
        classic_effects[kind]()
        return
    sound = start_maxwell_sound() if kind == "maxwell" else None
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
    finally:
        stop_maxwell_sound(sound)


# SHADOW_MAXWELL_3D_SOUND
def maxwell_sound_file():
    filename = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "maxwell-the-cat-theme.mp3"
    )
    if not os.path.isfile(filename):
        raise FileNotFoundError("Maxwell-Audiodatei fehlt: " + filename)
    return filename


def start_maxwell_sound():
    player = shutil.which("mpv")
    if not player:
        print(color("mpv fehlt. Installiere es mit: pkg install mpv", "93"))
        return None

    try:
        filename = maxwell_sound_file()
        return subprocess.Popen(
            [player, "--no-video", "--really-quiet",
             "--loop-file=inf", filename],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except (OSError, ValueError) as exc:
        print(f"Maxwell-Sound konnte nicht gestartet werden: {exc}")
        return None


def stop_maxwell_sound(process):
    if process is None:
        return
    try:
        process.terminate()
        process.wait(timeout=3)
    except subprocess.TimeoutExpired:
        process.kill()
    except OSError:
        pass






# SHADOW_VIDEO_LIBRARY
VIDEO_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
VIDEO_MEDIA_DIR = os.path.join(VIDEO_ROOT, "media")
VIDEO_CACHE_DIR = os.path.join(VIDEO_ROOT, "cache")
VIDEO_REGISTRY = os.path.join(VIDEO_ROOT, "videos.json")


def load_video_registry():
    os.makedirs(VIDEO_MEDIA_DIR, exist_ok=True)
    os.makedirs(VIDEO_CACHE_DIR, exist_ok=True)

    try:
        with open(VIDEO_REGISTRY, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, dict) and isinstance(data.get("videos"), list):
            return data["videos"]
    except (OSError, ValueError):
        pass

    return []


def save_video_registry(videos):
    temp = VIDEO_REGISTRY + ".tmp"
    with open(temp, "w", encoding="utf-8") as file:
        json.dump({"videos": videos}, file, ensure_ascii=False, indent=2)
    os.replace(temp, VIDEO_REGISTRY)


def next_video_id(videos):
    used = {
        int(item["id"])
        for item in videos
        if str(item.get("id", "")).isdigit()
    }
    number = 1
    while number in used:
        number += 1
    return number


def find_video_sources(filename):
    filename = os.path.expanduser(filename.strip())
    if not filename:
        return []

    direct_candidates = [
        filename,
        os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    ]
    for candidate in direct_candidates:
        if os.path.isfile(candidate):
            return [os.path.abspath(candidate)]

    wanted = os.path.basename(filename).casefold()
    roots = [os.path.expanduser("~"), "/storage/emulated/0"]
    ignored_dirs = {
        ".cache", ".git", "__pycache__", ".gradle", ".npm",
        "node_modules", "Android"
    }
    found = []
    seen = set()

    for root in roots:
        if not os.path.isdir(root):
            continue
        for current, dirs, files in os.walk(
            root, topdown=True, followlinks=False,
            onerror=lambda _error: None
        ):
            dirs[:] = [
                name for name in dirs
                if name not in ignored_dirs
                and os.path.realpath(os.path.join(current, name))
                    != os.path.realpath(VIDEO_ROOT)
            ]
            for name in files:
                if name.casefold() == wanted:
                    path = os.path.abspath(os.path.join(current, name))
                    real = os.path.realpath(path)
                    if real not in seen:
                        seen.add(real)
                        found.append(path)

    return sorted(found)


def add_video_file(source, display_name=None):
    matches = find_video_sources(source)

    if not matches:
        print(color(f'Datei nicht gefunden: "{source}"', "91"))
        print("Prüfe den Speicherzugriff mit: termux-setup-storage")
        return None

    if len(matches) > 1:
        print(color("Mehrere Dateien mit diesem Namen gefunden:", "93"))
        for index, path in enumerate(matches, 1):
            print(f"  {index}. {path}")
        try:
            choice = int(input("Welche Datei soll kopiert werden? Nummer: ").strip())
        except (ValueError, EOFError):
            print(color("Ungültige Auswahl.", "91"))
            return None
        if not 1 <= choice <= len(matches):
            print(color("Diese Auswahl gibt es nicht.", "91"))
            return None
        source = matches[choice - 1]
    else:
        source = matches[0]

    videos = load_video_registry()
    number = next_video_id(videos)
    original_name = os.path.basename(source)
    target = os.path.join(VIDEO_MEDIA_DIR, f"{number}_{original_name}")

    try:
        shutil.copy2(source, target)
    except OSError as exc:
        print(color(f"Video konnte nicht kopiert werden: {exc}", "91"))
        return None

    name = display_name or os.path.splitext(original_name)[0]
    entry = {
        "id": number,
        "name": name,
        "file": os.path.relpath(target, VIDEO_ROOT)
    }
    videos.append(entry)

    try:
        save_video_registry(videos)
    except OSError as exc:
        try:
            os.remove(target)
        except OSError:
            pass
        print(color(f"Video konnte nicht registriert werden: {exc}", "91"))
        return None

    print(color(f"Video hinzugefügt: Nummer {number} – {name}", "92"))
    print(f"Gefunden unter: {source}")
    print(f"Kopie: {target}")
    return entry


def ensure_video_library():
    videos = load_video_registry()
    rickroll = next(
        (item for item in videos if item.get("name") == "Rick Roll"),
        None
    )

    source = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "rickroll.mp4"
    )

    if rickroll is None and os.path.isfile(source):
        add_video_file(source, "Rick Roll")


def get_video_path(entry):
    return os.path.abspath(os.path.join(VIDEO_ROOT, entry["file"]))


def show_videos():
    videos = sorted(load_video_registry(), key=lambda item: int(item["id"]))

    print(color("\nSHADOW VIDEO LIBRARY", "96"))
    if not videos:
        print("Noch keine Videos vorhanden.")
    else:
        for item in videos:
            path = get_video_path(item)
            status = "" if os.path.isfile(path) else " [DATEI FEHLT]"
            print(
                f"  {color(str(item['id']), '92'):>8}  "
                f"{item['name']}{status}"
            )

    print("\nNeues Video: /Video-Add \"dateiname.mp4\"")
    print("Abspielen: /Video oder /Video <nummer>")


def play_video_entry(entry):
    path = get_video_path(entry)
    if not os.path.isfile(path):
        print(color(f"Videodatei fehlt: {path}", "91"))
        return

    video_ascii_play(path, entry["name"], int(entry["id"]))


def video_command(argument=""):
    videos = sorted(load_video_registry(), key=lambda item: int(item["id"]))
    if not videos:
        print("Keine Videos registriert. Nutze /Video-Add \"dateiname.mp4\".")
        return

    if argument.strip():
        try:
            number = int(argument.strip())
        except ValueError:
            print(color("Bitte eine gültige Video-Nummer angeben.", "91"))
            return
    else:
        show_videos()
        try:
            number = int(input("\nVideo-Nummer auswählen: ").strip())
        except (ValueError, EOFError):
            print(color("Ungültige Auswahl.", "91"))
            return

    entry = next((item for item in videos if int(item["id"]) == number), None)
    if entry is None:
        print(color("Diese Video-Nummer gibt es nicht.", "91"))
        return

    play_video_entry(entry)


def video_delete_command(argument):
    try:
        number = int(argument.strip())
    except ValueError:
        print(color("Verwendung: /Video-Del <nummer>", "93"))
        return

    videos = load_video_registry()
    entry = next(
        (item for item in videos if int(item["id"]) == number),
        None
    )

    if entry is None:
        print(color("Diese Video-Nummer gibt es nicht.", "91"))
        return

    print(f"Video: {entry['name']} (Nummer {number})")
    if input("Wirklich löschen? [j/N]: ").strip().lower() not in ("j", "ja"):
        print("Löschen abgebrochen.")
        return

    path = get_video_path(entry)
    videos.remove(entry)

    try:
        save_video_registry(videos)
    except OSError as exc:
        print(color(f"Registry konnte nicht aktualisiert werden: {exc}", "91"))
        return

    try:
        if os.path.isfile(path):
            os.remove(path)
    except OSError as exc:
        print(color(f"Videokopie konnte nicht gelöscht werden: {exc}", "91"))

    for filename in os.listdir(VIDEO_CACHE_DIR):
        if filename.startswith(f"video_{number}_") and (
            filename.endswith(".gz") or filename.endswith(".gz.tmp")
        ):
            try:
                os.remove(os.path.join(VIDEO_CACHE_DIR, filename))
            except OSError as exc:
                print(color(f"Cache konnte nicht gelöscht werden: {exc}", "91"))

    print(color(f"Video {number} – {entry['name']} gelöscht.", "92"))


def video_add_command(argument):
    try:
        args = shlex.split(argument)
    except ValueError:
        print(color("Ungültige Anführungszeichen im Dateipfad.", "91"))
        return

    if len(args) != 1:
        print(color('Verwendung: /Video-Add "dateiname.mp4"', "93"))
        return

    add_video_file(args[0])


def _rickroll_ascii_frame(raw, width, height, chars):
    lookup = bytes(ord(chars[i * (len(chars) - 1) // 255]) for i in range(256))
    pixels = raw.translate(lookup)
    return b"\n".join(
        pixels[y * width:(y + 1) * width]
        for y in range(height)
    )


def video_ascii_play(video, title, video_id):
    video = os.path.abspath(video)
    ffmpeg = shutil.which("ffmpeg")
    mpv = shutil.which("mpv")
    fps = 120
    chars = " .:-=+*#%@"

    if not os.path.isfile(video):
        print(color(f"Videodatei fehlt: {video}", "91"))
        return
    if not ffmpeg or not mpv:
        print(color("Bitte ffmpeg und mpv installieren: pkg install ffmpeg mpv", "91"))
        return

    terminal = shutil.get_terminal_size((80, 24))
    width = max(40, terminal.columns - 1)
    height = max(8, terminal.lines - 2)
    raw_size = width * height
    frame_size = raw_size + height - 1

    stat = os.stat(video)
    metadata = {
        "version": 1,
        "video_path": os.path.realpath(video),
        "video_size": stat.st_size,
        "video_mtime_ns": stat.st_mtime_ns,
        "width": width,
        "height": height,
        "fps": fps,
    }

    os.makedirs(VIDEO_CACHE_DIR, exist_ok=True)
    cache = os.path.join(
        VIDEO_CACHE_DIR,
        f"video_{video_id}_{width}x{height}_{fps}.gz"
    )
    temp_cache = cache + ".tmp"

    def read_exact(stream, amount):
        data = bytearray()
        while len(data) < amount:
            chunk = stream.read(amount - len(data))
            if not chunk:
                break
            data.extend(chunk)
        return bytes(data)

    def valid_cache():
        try:
            with gzip.open(cache, "rb") as file:
                saved = json.loads(file.readline().decode("utf-8"))
                return saved == metadata and len(file.read(frame_size)) == frame_size
        except (OSError, ValueError, EOFError, json.JSONDecodeError):
            return False

    if not valid_cache():
        print(color("\nASCII-Video wird einmalig vorbereitet ...", "96"))
        decoder = None
        frame_count = 0

        try:
            decoder = subprocess.Popen(
                [
                    ffmpeg, "-hide_banner", "-loglevel", "error",
                    "-i", video, "-an", "-vf",
                    f"fps={fps},crop=iw/1.3:ih/1.3:(iw-iw/1.3)/2:(ih-ih/1.3)/2,scale={width}:{height},format=gray",
                    "-f", "rawvideo", "-pix_fmt", "gray", "pipe:1"
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL
            )

            with gzip.open(temp_cache, "wb", compresslevel=1) as output:
                output.write((json.dumps(metadata) + "\n").encode("utf-8"))

                while True:
                    raw = read_exact(decoder.stdout, raw_size)
                    if not raw:
                        break
                    if len(raw) != raw_size:
                        raise RuntimeError("Unvollständiger Videoframe.")
                    output.write(_rickroll_ascii_frame(raw, width, height, chars))
                    frame_count += 1

            decoder.stdout.close()
            result = decoder.wait()
            decoder = None

            if result != 0 or frame_count == 0:
                raise RuntimeError("FFmpeg konnte das Video nicht vollständig umwandeln.")

            os.replace(temp_cache, cache)
            print(color(
                f"ASCII-Cache erstellt: {frame_count} Frames",
                "92"
            ))

        except (OSError, RuntimeError, KeyboardInterrupt) as exc:
            if decoder:
                decoder.terminate()
                decoder.wait()
            if os.path.exists(temp_cache):
                os.remove(temp_cache)
            if isinstance(exc, KeyboardInterrupt):
                print("\nVorbereitung abgebrochen.")
            else:
                print(color(f"Vorbereitung fehlgeschlagen: {exc}", "91"))
            return

    audio = None
    cache_file = None
    ipc = None
    ipc_path = os.path.join(os.path.expanduser("~"), f".shadow_mpv_{os.getpid()}.sock")

    try:
        cache_file = gzip.open(cache, "rb")
        cache_file.readline()

        print(color(f"{title} // ASCII CACHE // 120 FPS // STRG+C beendet", "96"))
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()

        if os.path.exists(ipc_path):
            os.unlink(ipc_path)

        audio = subprocess.Popen(
            [mpv, "--no-video", "--really-quiet",
             "--loop-file=inf", f"--input-ipc-server={ipc_path}", video],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        ipc = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        connect_deadline = time.monotonic() + 5.0

        while True:
            try:
                ipc.connect(ipc_path)
                break
            except OSError:
                if time.monotonic() >= connect_deadline:
                    raise RuntimeError("MPV-IPC konnte nicht gestartet werden.")
                time.sleep(0.02)

        ipc.settimeout(0.2)
        ipc_buffer = bytearray()

        def get_mpv_time(request_id):
            ipc.sendall(
                (json.dumps({
                    "command": ["get_property", "time-pos"],
                    "request_id": request_id
                }) + "\n").encode("utf-8")
            )

            response_deadline = time.monotonic() + 5.0

            while time.monotonic() < response_deadline:
                try:
                    ipc_buffer.extend(ipc.recv(4096))
                except socket.timeout:
                    continue

                while b"\n" in ipc_buffer:
                    line, _, rest = ipc_buffer.partition(b"\n")
                    ipc_buffer[:] = rest

                    try:
                        message = json.loads(line.decode("utf-8"))
                    except (ValueError, UnicodeDecodeError):
                        continue

                    if message.get("request_id") == request_id:
                        if message.get("error") != "success":
                            return None
                        data = message.get("data")
                        return float(data) if data is not None else None

            return None

        playback_pos = 0.0
        request_id = 0

        while playback_pos is None or playback_pos <= 0.675:
            if audio.poll() is not None:
                raise RuntimeError("MPV wurde unerwartet beendet.")
            request_id += 1
            playback_pos = get_mpv_time(request_id)
            if playback_pos is None:
                time.sleep(0.02)

        frame_index = max(0, int((playback_pos - 0.675) * fps))
        frame = b""

        for _ in range(frame_index + 1):
            frame = read_exact(cache_file, frame_size)
            if len(frame) != frame_size:
                raise RuntimeError("ASCII-Cache ist beschädigt.")

        interval = 1.0 / fps
        deadline = time.perf_counter()

        while True:
            sys.stdout.write(
                "\033[H" +
                color(f"SHADOW VIDEO // {title}", "96") +
                "\n" + frame.decode("ascii") + "\n"
            )
            sys.stdout.flush()

            deadline += interval
            delay = deadline - time.perf_counter()
            if delay > 0:
                time.sleep(delay)

            frame = read_exact(cache_file, frame_size)
            if not frame:
                cache_file.close()
                cache_file = gzip.open(cache, "rb")
                cache_file.readline()
                frame = read_exact(cache_file, frame_size)

            if len(frame) != frame_size:
                raise RuntimeError("ASCII-Cache ist beschädigt.")

    except KeyboardInterrupt:
        print(color(f"\n{title} beendet.", "90"))
    except (OSError, RuntimeError, ValueError) as exc:
        print(color(f"Video-Fehler: {exc}", "91"))
    finally:
        if ipc:
            ipc.close()
        if os.path.exists(ipc_path):
            os.unlink(ipc_path)
        if cache_file:
            cache_file.close()
        if audio:
            audio.terminate()
            try:
                audio.wait(timeout=3)
            except subprocess.TimeoutExpired:
                audio.kill()


def rickroll_cached_3d():
    ensure_video_library()
    videos = load_video_registry()
    entry = next(
        (item for item in videos if item.get("name") == "Rick Roll"),
        None
    )
    if entry is None:
        print(color("Rick Roll ist nicht in der Videobibliothek registriert.", "91"))
        return
    play_video_entry(entry)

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



# SHADOWTOOLS_2_FEATURES

def device_info():
    print(color("\nGERÄTEINFORMATIONEN", "96"))
    print(f"Gerät: {platform.machine()}")
    print(f"Prozessor: {platform.processor() or 'Nicht verfügbar'}")
    print(f"Architektur: {platform.architecture()[0]}")
    print(f"Plattform: {platform.platform()}")
    print(f"Python: {platform.python_version()}")


def storage_info():
    print(color("\nSPEICHERINFORMATIONEN", "96"))
    paths = [("/", "Android-System"), (os.path.expanduser("~"), "Termux")]
    for path, name in paths:
        try:
            total, used, free = shutil.disk_usage(path)
            print(f"\n{name}: {path}")
            print(f"Gesamt: {total / 1024**3:.2f} GB")
            print(f"Belegt: {used / 1024**3:.2f} GB")
            print(f"Frei:   {free / 1024**3:.2f} GB")
        except OSError as exc:
            print(f"{name}: {exc}")


def battery_info():
    print(color("\nAKKUINFORMATIONEN", "96"))
    command = shutil.which("termux-battery-status")
    if not command:
        print("Nicht verfügbar. Termux:API-App und Paket werden benötigt.")
        print("Paketinstallation: pkg install termux-api")
        return
    try:
        result = subprocess.run(
            [command], capture_output=True, text=True, timeout=8
        )
        if result.returncode == 0:
            print(result.stdout.strip())
        else:
            print(result.stderr.strip() or "Akkuabfrage fehlgeschlagen.")
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Fehler: {exc}")


def process_info():
    print(color("\nLAUFENDE PROZESSE", "96"))
    command = shutil.which("ps")
    if not command:
        print("ps ist nicht verfügbar.")
        return
    try:
        result = subprocess.run(
            [command, "-A"], capture_output=True, text=True, timeout=8
        )
        print("\n".join(result.stdout.splitlines()[:35]))
        if result.returncode:
            print(result.stderr.strip())
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Fehler: {exc}")


def system_info():
    print(color("\nSYSTEMINFORMATIONEN", "96"))
    print(f"Betriebssystem: {platform.system()}")
    print(f"Release: {platform.release()}")
    print(f"Version: {platform.version()}")
    print(f"Hostname: {platform.node()}")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Arbeitsverzeichnis: {os.getcwd()}")
    print(f"Benutzerverzeichnis: {os.path.expanduser('~')}")


def network_ip():
    print(color("\nNETZWERK / IP", "96"))
    try:
        hostname = socket.gethostname()
        print(f"Hostname: {hostname}")
        addresses = sorted({
            item[4][0]
            for item in socket.getaddrinfo(hostname, None)
            if item[4][0] and ":" not in item[4][0]
        })
        print("Lokale IPv4: " + (", ".join(addresses) if addresses else "Nicht gefunden"))
    except OSError as exc:
        print(f"Lokale IP: {exc}")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("1.1.1.1", 53))
            print(f"Aktive lokale IPv4: {sock.getsockname()[0]}")
    except OSError:
        print("Aktive lokale IPv4: Nicht verfügbar")
    try:
        with urllib.request.urlopen("https://api.ipify.org", timeout=5) as response:
            print(f"Öffentliche IP: {response.read(100).decode().strip()}")
    except Exception:
        print("Öffentliche IP: Nicht abrufbar")


def dns_lookup(domain):
    domain = domain.strip()
    if not domain or len(domain) > 253 or any(c.isspace() for c in domain):
        print("Bitte eine gültige Domain angeben.")
        return
    try:
        results = socket.getaddrinfo(domain, None)
        addresses = sorted({item[4][0] for item in results})
        print(color(f"\nDNS // {domain}", "96"))
        for address in addresses:
            print(f"  {address}")
    except socket.gaierror as exc:
        print(f"DNS-Abfrage fehlgeschlagen: {exc}")


def ping_host(host):
    host = host.strip()
    if not host or any(c.isspace() for c in host) or host.startswith("-"):
        print("Bitte einen gültigen Hostnamen oder eine IP angeben.")
        return
    command = shutil.which("ping")
    if not command:
        print("ping ist nicht verfügbar.")
        return
    print(color(f"\nPING // {host}", "96"))
    try:
        result = subprocess.run(
            [command, "-c", "4", "-W", "3", host],
            capture_output=True, text=True, timeout=16
        )
        print(result.stdout or result.stderr)
    except subprocess.TimeoutExpired:
        print("Ping-Zeitlimit überschritten.")
    except OSError as exc:
        print(f"Fehler: {exc}")


def speed_test():
    print(color("\nINTERNET SPEED TEST", "96"))
    print("Lädt ungefähr 1 MB Testdaten herunter.")
    print("Der Test misst nur die Downloadgeschwindigkeit.")
    try:
        start = time.perf_counter()
        with urllib.request.urlopen(
            "https://speed.cloudflare.com/__down?bytes=1000000", timeout=20
        ) as response:
            data = response.read(1_100_000)
        elapsed = time.perf_counter() - start
        if not data or elapsed <= 0:
            print("Keine gültigen Testdaten erhalten.")
            return
        mbps = len(data) * 8 / elapsed / 1_000_000
        print(f"Daten: {len(data) / 1_000_000:.2f} MB")
        print(f"Zeit: {elapsed:.2f} Sekunden")
        print(color(f"Download: {mbps:.2f} Mbit/s", "92"))
    except Exception as exc:
        print(f"Speedtest fehlgeschlagen: {exc}")


def calculator(expression):
    import operator
    operators = {
        ast.Add: operator.add, ast.Sub: operator.sub,
        ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod,
        ast.Pow: operator.pow, ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }
    try:
        tree = ast.parse(expression, mode="eval")
        nodes = list(ast.walk(tree))
        if len(nodes) > 50:
            raise ValueError("Rechnung ist zu komplex.")

        def calculate(node):
            if isinstance(node, ast.Expression):
                return calculate(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                if abs(node.value) > 10**12:
                    raise ValueError("Zahl ist zu groß.")
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in operators:
                left, right = calculate(node.left), calculate(node.right)
                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent darf höchstens 10 sein.")
                result = operators[type(node.op)](left, right)
                if isinstance(result, (int, float)) and abs(result) > 10**100:
                    raise ValueError("Ergebnis ist zu groß.")
                return result
            if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
                return operators[type(node.op)](calculate(node.operand))
            raise ValueError("Nur Zahlen und Grundrechenarten sind erlaubt.")

        result = calculate(tree)
        print(color(f"Ergebnis: {result}", "92"))
    except ZeroDivisionError:
        print("Division durch null ist nicht möglich.")
    except (ValueError, SyntaxError, OverflowError) as exc:
        print(f"Ungültige Rechnung: {exc}")


def convert_units(value_text, unit):
    try:
        value = float(value_text.replace(",", "."))
    except ValueError:
        print("Bitte einen gültigen Zahlenwert angeben.")
        return

    conversions = {
        "km": ("m", 1000), "m": ("km", 0.001),
        "cm": ("m", 0.01), "mm": ("m", 0.001),
        "kg": ("g", 1000), "g": ("kg", 0.001),
        "gb": ("mb", 1000), "mb": ("gb", 0.001),
        "gbib": ("mib", 1024), "mib": ("gbib", 1 / 1024),
        "h": ("min", 60), "min": ("h", 1 / 60),
        "minsec": ("s", 60), "smin": ("min", 1 / 60),
        "c": ("f", lambda x: x * 9 / 5 + 32),
        "f": ("c", lambda x: (x - 32) * 5 / 9),
    }
    key = unit.lower()
    if key not in conversions:
        print("Einheiten: km, m, cm, mm, kg, g, GB, MB, GBib, MiB, h, min, minsec, smin, C, F")
        return
    target, factor = conversions[key]
    result = factor(value) if callable(factor) else value * factor
    print(f"{value:g} {unit} = {result:g} {target}")


def hash_text(value):
    import hashlib
    print("SHA-256:", hashlib.sha256(value.encode("utf-8")).hexdigest())


def base64_tool(value):
    import base64
    mode = input("Kodieren oder dekodieren? [k/d]: ").strip().lower()
    try:
        if mode in ("k", "kodieren", "encode"):
            print(base64.b64encode(value.encode()).decode())
        elif mode in ("d", "dekodieren", "decode"):
            print(base64.b64decode(value, validate=True).decode("utf-8"))
        else:
            print("Bitte k oder d eingeben.")
    except Exception as exc:
        print(f"Base64-Fehler: {exc}")


def timestamp_tool(value):
    try:
        if value:
            moment = datetime.fromtimestamp(float(value))
        else:
            moment = datetime.now()
        print("Lokal:", moment.strftime("%Y-%m-%d %H:%M:%S"))
        print("Unix:", int(moment.timestamp()))
    except (ValueError, OverflowError, OSError):
        print("Ungültiger Zeitstempel.")


def ascii_tool(value):
    alphabet = {
        "A": [" ### ", "#   #", "#####", "#   #", "#   #"],
        "B": ["#### ", "#   #", "#### ", "#   #", "#### "],
        "C": [" ####", "#    ", "#    ", "#    ", " ####"],
        "D": ["#### ", "#   #", "#   #", "#   #", "#### "],
        "E": ["#####", "#    ", "#### ", "#    ", "#####"],
        "F": ["#####", "#    ", "#### ", "#    ", "#    "],
        "G": [" ####", "#    ", "# ###", "#   #", " ####"],
        "H": ["#   #", "#   #", "#####", "#   #", "#   #"],
        "I": ["#####", "  #  ", "  #  ", "  #  ", "#####"],
        "J": ["#####", "   # ", "   # ", "#  # ", " ##  "],
        "K": ["#   #", "#  # ", "###  ", "#  # ", "#   #"],
        "L": ["#    ", "#    ", "#    ", "#    ", "#####"],
        "M": ["#   #", "## ##", "# # #", "#   #", "#   #"],
        "N": ["#   #", "##  #", "# # #", "#  ##", "#   #"],
        "O": [" ### ", "#   #", "#   #", "#   #", " ### "],
        "P": ["#### ", "#   #", "#### ", "#    ", "#    "],
        "Q": [" ### ", "#   #", "# # #", "#  ##", " ####"],
        "R": ["#### ", "#   #", "#### ", "#  # ", "#   #"],
        "S": [" ####", "#    ", " ### ", "    #", "#### "],
        "T": ["#####", "  #  ", "  #  ", "  #  ", "  #  "],
        "U": ["#   #", "#   #", "#   #", "#   #", " ### "],
        "V": ["#   #", "#   #", "#   #", " # # ", "  #  "],
        "W": ["#   #", "#   #", "# # #", "## ##", "#   #"],
        "X": ["#   #", " # # ", "  #  ", " # # ", "#   #"],
        "Y": ["#   #", " # # ", "  #  ", "  #  ", "  #  "],
        "Z": ["#####", "   # ", "  #  ", " #   ", "#####"],
    }
    value = value.upper()[:20]
    for row in range(5):
        print("  ".join(alphabet.get(c, ["     "] * 5)[row] for c in value))


def color_tool():
    print(color("\nSHADOW COLOR TEST", "96"))
    for code in range(30, 38):
        print(f"\033[{code}m  Farbe {code}  \033[0m", end="")
    print()
    for code in range(90, 98):
        print(f"\033[{code}m  Farbe {code}  \033[0m", end="")
    print("\nWenn du Farben siehst, unterstützt dein Terminal ANSI-Farben.")


def stopwatch():
    print(color("\nSTOPPUHR", "96"))
    input("Enter startet die Stoppuhr ...")
    start = time.perf_counter()
    print("Läuft. Mit STRG+C stoppen.")
    try:
        while True:
            elapsed = time.perf_counter() - start
            print(f"\rZeit: {elapsed:09.2f} Sekunden", end="", flush=True)
            time.sleep(0.05)
    except KeyboardInterrupt:
        print(f"\nGestoppt nach {time.perf_counter() - start:.2f} Sekunden.")


def timer_tool(seconds):
    try:
        seconds = int(seconds)
        if not 1 <= seconds <= 86400:
            raise ValueError
    except ValueError:
        print("Bitte eine Zeit zwischen 1 und 86400 Sekunden angeben.")
        return
    print(color("\nTIMER", "96"))
    try:
        while seconds:
            minutes, remaining = divmod(seconds, 60)
            print(f"\rVerbleibend: {minutes:02d}:{remaining:02d}", end="", flush=True)
            time.sleep(1)
            seconds -= 1
        print(color("\nZeit abgelaufen!", "92"))
    except KeyboardInterrupt:
        print("\nTimer abgebrochen.")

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
    elif command == "device":
        device_info()
    elif command == "storage":
        storage_info()
    elif command == "battery":
        battery_info()
    elif command == "processes":
        process_info()
    elif command == "sysinfo":
        system_info()
    elif command == "ip":
        network_ip()
    elif command == "dns":
        dns_lookup(arg or input("Domain: ").strip())
    elif command == "ping":
        ping_host(arg or input("Host: ").strip())
    elif command == "speed":
        speed_test()
    elif command == "calc":
        calculator(arg or input("Rechnung: ").strip())
    elif command == "convert":
        parts = arg.split()
        if len(parts) == 2:
            convert_units(parts[0], parts[1])
        else:
            print("Beispiel: /convert 5 km")
    elif command == "hash":
        hash_text(arg or input("Text: "))
    elif command == "base64":
        base64_tool(arg or input("Text: "))
    elif command == "timestamp":
        timestamp_tool(arg)
    elif command == "ascii":
        ascii_tool(arg or input("Text: "))
    elif command == "videos":
        show_videos()
    elif command == "video":
        video_command(arg)
    elif command == "video-add":
        video_add_command(arg)
    elif command == "video-del":
        video_delete_command(arg)
    elif command == "color":
        color_tool()
    elif command == "stopwatch":
        stopwatch()
    elif command == "timer":
        timer_tool(arg)
    elif command == "about":
        print(f"{APP_NAME} v{VERSION} | Python {platform.python_version()} | {platform.system()}")
        print("Lokales Toolset. Führt keine beliebigen Shell-Befehle aus.")
    elif command in ("exit", "quit", "q"):
        RUNNING = False
    else:
        print(color(f"Unbekannter Befehl: {command}. {PREFIX}menu zeigt alle Befehle.", "91"))


def main():
    global RUNNING

    ensure_video_library()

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
