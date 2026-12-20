# Installer norsk i The Legend of Zelda: Breath of the Wild

Bruk Savage Wind · Switch 1.9.0. Denne pakken passer ikke til Wii U eller Cemu.

## Før du begynner

Bruk din egen lovlig anskaffede spillkopi. Du trenger Python 3.10 eller nyere. Sjekk i terminalen med `python3 --version`. På SteamOS kan du bruke skrivebordsmodus og en terminal i et Linux-miljø som har tilgang til spillmappa.

## Lag modden

1. Lukk spillet. Last ned `BOTW-Norsk-v0.1.0.zip` og `SHA256SUMS.txt` fra https://github.com/mortelil/botw-norsk/releases/latest. Velg den navngitte ZIP-fila under utgivelsen.
2. Åpne en terminal i nedlastingsmappa og kjør `sha256sum -c SHA256SUMS.txt`. Fortsett bare ved godkjent kontroll.
3. Pakk ut ZIP-fila i en ny, skrivbar mappe. Åpne mappa med `LESMEG.txt` i terminalen.
4. Finn spillets `romfs`-mappe. Mappa må inneholde den uendrede fila `Pack/Bootup_USen.pack`.
5. Bytt ut eksempelstien i kommandoen under med stien til denne mappa. Behold anførselstegnene.

```sh
python3 patcher/norsk.py "/sti/til/romfs"
```

6. Vent til terminalen viser «Ferdig». Originalene blir bare lest. Kopier hele mappa `Norsk` fra `lokalt` til kjøremiljøets mods-mappe. Ved standardoppsettet som ble undersøkt, ligger `mods` ved siden av Savage Wind-AppImage-fila.
7. Sjekk at du nå har `mods/Norsk/romfs/Pack/Bootup_USen.pack`. Unngå dobbelt mappenavn. Aktiver Norsk i modmenyen, velg amerikansk engelsk og start på nytt.
8. Åpne utstyrsmenyen og les en gjenstandsbeskrivelse. Se etter norsk tekst og riktige bokstaver. Ved problemer, slå av andre tekstmodder og prøv igjen.

## Yuzu på PC

Bruk samme Switch-versjon og uendrede spillfiler som beskrevet ovenfor. Følg trinn 3–5 for å lage språkpakken. Når verktøyet viser «Ferdig», høyreklikker du på spillet i Yuzu og velger **Open Mod Data Location**. Kopier hele mappa `Norsk` fra `lokalt` dit. Sjekk at stien under denne mappa er `Norsk/romfs/Pack/Bootup_USen.pack`. Aktiver Norsk under spillets tillegg og velg amerikansk engelsk. Start spillet på nytt.

## Fjern oversettelsen

Lukk spillet og flytt `Norsk` ut av modmappa. Start spillet på nytt.

[Hjelp og konflikter](https://github.com/mortelil/botw-norsk/blob/main/docs/FEILSOKING.md)
