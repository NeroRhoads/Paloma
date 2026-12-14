#!/usr/bin/env python3
"""Convierte el código de DAVx⁵ (davx5-ose) en Paloma.

Uso: python3 preparar.py original   (carpeta con el código de DAVx⁵; lo hace el workflow).
Si el código original cambió y algo ya no coincide, se detiene diciendo qué.
"""
import pathlib
import re
import sys

R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
errores = []


def leer(ruta):
    return (R / ruta).read_text(encoding="utf-8")


def escribir(ruta, texto):
    p = R / ruta
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texto, encoding="utf-8")


def reemplazar(ruta, viejo, nuevo, descripcion):
    try:
        texto = leer(ruta)
    except FileNotFoundError:
        errores.append(f"{descripcion}: no existe {ruta}")
        return
    n = texto.count(viejo)
    if n != 1:
        errores.append(f"{descripcion}: se esperaba 1 coincidencia en {ruta} y hay {n}")
        return
    escribir(ruta, texto.replace(viejo, nuevo))
    print(f"OK  {descripcion}")


# 1. ID de la app: gonzalo.paloma (los proveedores internos salen del ID solos)
reemplazar(
    "app-ose/build.gradle.kts",
    'applicationId = "at.bitfire.davdroid"',
    'applicationId = "gonzalo.paloma"',
    "ID de la app",
)

# 2. Tipos de cuenta propios, para que no choque con DAVx⁵ si están los dos instalados
CADENAS = "core/src/main/res/values/strings.xml"
reemplazar(
    CADENAS,
    '<string name="account_type" translatable="false">bitfire.at.davdroid</string>',
    '<string name="account_type" translatable="false">gonzalo.paloma</string>',
    "tipo de cuenta",
)
reemplazar(
    CADENAS,
    '<string name="account_type_address_book" translatable="false">at.bitfire.davdroid.address_book</string>',
    '<string name="account_type_address_book" translatable="false">gonzalo.paloma.address_book</string>',
    "tipo de cuenta de agendas",
)
reemplazar(
    "build-logic/src/main/kotlin/davx5/buildlogic/CommonBuildConfigPlugin.kt",
    'ResValue("$it.account", ',
    'ResValue("gonzalo.paloma.account", ',
    "tipo de cuenta interno (DB)",
)

# 3. Nombre visible: DAVx⁵ -> Paloma (menos los textos que hablan del DAVx⁵ original)
NO_TOCAR = ("download",)
total = 0
archivos = [R / CADENAS] + sorted((R / "l10n/translations/ose").glob("values*/strings.xml"))
if len(archivos) < 10:
    errores.append("Traducciones: no está l10n/translations/ose (¿falta --recurse-submodules?)")


def cambiar(m):
    global total
    if any(x in m.group(1) for x in NO_TOCAR) or "DAVx⁵" not in m.group(0):
        return m.group(0)
    total += 1
    return m.group(0).replace("DAVx⁵", "Paloma")


for ruta in archivos:
    texto = ruta.read_text(encoding="utf-8")
    nuevo = re.sub(r'<string name="([^"]+)"[^>]*>.*?</string>', cambiar, texto, flags=re.S)
    if nuevo != texto:
        ruta.write_text(nuevo, encoding="utf-8")
print(f"OK  textos DAVx⁵ -> Paloma ({total} textos)")
if 'name="app_name" translatable="false">Paloma<' not in leer(CADENAS):
    errores.append("app_name no quedó como Paloma (¿cambió strings.xml?)")
if total < 20:
    errores.append(f"Textos: solo se cambiaron {total} (¿cambiaron las traducciones?)")

# 4. Ícono: paloma mensajera con una carta, sobre azul petróleo
FRENTE = r'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <group
        android:pivotX="54"
        android:pivotY="54"
        android:scaleX="0.74"
        android:scaleY="0.74">
    <group
        android:translateX="2"
        android:translateY="0">
        <path
            android:fillColor="#9AA9B3"
            android:pathData="M36,60 L18,53 L17,59 L15,64 L17,70 L36,67 Z" />
        <path
            android:fillColor="#6F808C"
            android:pathData="M18,53 L17,59 L15,64 L17,70 L21,69 L21,55 Z" />
        <path
            android:fillColor="#E6EBEE"
            android:pathData="M31,61 Q40,51 55,51 Q62,46 66,40 Q71,35 77,38 Q82,41 81,46 Q79,50 75,52 Q73,62 60,68 Q46,73 33,67 Q28,64 31,61 Z" />
        <path
            android:fillColor="#C9D3D9"
            android:pathData="M40,68 Q56,70 66,62 Q72,57 74,52 Q75,61 63,68 Q50,74 40,68 Z" />
        <path
            android:fillColor="#6FAE98"
            android:pathData="M66.5,43 Q70,47 71.5,51.5 Q68,51 65,48 Z" />
        <path
            android:fillColor="#F6F8F9"
            android:pathData="M42,56 Q36,38 46,20 Q50,30 58,38 Q64,44 64,50 Q55,56 42,56 Z" />
        <path
            android:fillColor="#B5C2CA"
            android:pathData="M46,20 Q44,30 46,40 L50,40 Q48,31 49,25 Z M49,25 Q49,34 52,42 L55,42 Q52,34 52,29 Z M52,29 Q54,37 57,44 L60,44 Q56,37 55,33 Z" />
        <path
            android:fillColor="#F3E3C3"
            android:pathData="M80.5,45.5 L92,48 L90.5,57 L79,54.5 Z" />
        <path
            android:fillColor="#C2502E"
            android:pathData="M80.5,45.5 L86,52.4 L92,48 L91.6,50.2 L85.7,54.6 L80.1,47.7 Z" />
        <path
            android:fillColor="#E07B5A"
            android:pathData="M80,42 L86,44.5 L80,46.5 Z" />
        <path
            android:fillColor="#E8892B"
            android:pathData="M72.4,41.5 a2.3,2.3 0 1,0 4.6,0 a2.3,2.3 0 1,0 -4.6,0 Z" />
        <path
            android:fillColor="#1A1A1A"
            android:pathData="M73.6,41.5 a1.1,1.1 0 1,0 2.2,0 a1.1,1.1 0 1,0 -2.2,0 Z" />
    </group>
    </group>
</vector>
'''
MONO = r'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <group
        android:pivotX="54"
        android:pivotY="54"
        android:scaleX="0.74"
        android:scaleY="0.74">
    <group
        android:translateX="2"
        android:translateY="0">
        <path
            android:fillColor="#FFFFFFFF"
            android:pathData="M36,67 L17,70 L15,64 L17,59 L18,53 L36,60 Z M31,61 Q40,51 55,51 Q62,46 66,40 Q71,35 77,38 Q82,41 81,46 Q79,50 75,52 Q73,62 60,68 Q46,73 33,67 Q28,64 31,61 Z M42,56 Q36,38 46,20 Q50,30 58,38 Q64,44 64,50 Q55,56 42,56 Z M80,42 L86,44.5 L80,46.5 Z M80.5,45.5 L92,48 L90.5,57 L79,54.5 Z M73.4,41.5 a1.3,1.3 0 1,0 2.6,0 a1.3,1.3 0 1,0 -2.6,0 Z" />
    </group>
    </group>
</vector>
'''
FONDO = r'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#1E5F74"
        android:pathData="M0,0 L108,0 L108,108 L0,108 Z" />
</vector>
'''
ADAPTATIVO = '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/paloma_fondo" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/paloma_mono" />
</adaptive-icon>
'''
RES = "core/src/main/res"
if not (R / RES / "mipmap-anydpi-v26/ic_launcher.xml").exists():
    errores.append("Ícono: no existe mipmap-anydpi-v26/ic_launcher.xml (¿cambió el ícono?)")
else:
    escribir(f"{RES}/drawable/ic_launcher_foreground.xml", FRENTE)
    escribir(f"{RES}/drawable/paloma_mono.xml", MONO)
    escribir(f"{RES}/drawable/paloma_fondo.xml", FONDO)
    escribir(f"{RES}/mipmap-anydpi-v26/ic_launcher.xml", ADAPTATIVO)
    print("OK  ícono de Paloma")

if errores:
    print("\n*** El código de DAVx⁵ cambió; esto no se pudo aplicar: ***")
    for e in errores:
        print(" - " + e)
    sys.exit(1)
print("\nPaloma lista para compilar.")
