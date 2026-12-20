# Installer norsk i Breath of the Wild

v0.2.0 har to ferdigbygde ZIP-pakker. Ingen Python er nødvendig. Begge erstatter **EUen / English (UK)**. Bruk egen spillkopi, lukk spillet og slå av gammel norsk USen-mod og andre tekstmodder før installasjon.

## Switch / Yuzu / Savage Wind

Bruk `BOTW-Norsk-Switch-EUen-v0.2.0.zip`, bygget fra **Switch 1.9.0**.

1. I Yuzu: Høyreklikk BOTW og velg **Open Mod Data Location**. I Savage Wind: åpne modmappen for BOTW.
2. Pakk ut ZIP-en der. Stien skal bli `Norsk/romfs/Pack/Bootup_EUen.pack` uten en ekstra ZIP-mappe rundt `Norsk`.
3. Aktiver **Norsk** i spillets mod-/tilleggsinnstillinger.
4. Velg **English (UK)**. Bruk europeisk region dersom kjøremiljøet skiller språk og region. Start spillet på nytt.

På fysisk Switch med et eksisterende Atmosphere-oppsett: Kopier innholdet i `Norsk/romfs` til `atmosphere/contents/01007EF00011E000/romfs/` på SD-kortet. Velg engelsk og europeisk region. Dette er ikke testet på konsoll.

## Wii U / Cemu – EU, 1.5.0 (v208)

Bruk `BOTW-Norsk-WiiU-Cemu-EUen-v0.2.0.zip`.

Bygget fra den leverte EU-engelske oppdateringsfila for **1.5.0 (v208)**. Arkivet inneholder også DLC-tekster, men pakken installerer ikke DLC eller spilloppdateringen. Modden er ikke prøvekjørt i spillet.

1. Åpne Cemus `graphicPacks`-mappe (ikke `downloadedGraphicPacks`).
2. Pakk ut ZIP-en der. Du skal få `Norsk/rules.txt` og `Norsk/content/Pack/Bootup_EUen.pack`.
3. Åpne **Options → Graphic packs → The Legend of Zelda: Breath of the Wild → Mods** og aktiver **Norsk (EUen)**.
4. Bruk europeisk spillutgave (tittel-ID `00050000101C9500`) og engelsk konsollspråk. Start spillet på nytt.

På fysisk Wii U med eksisterende SDCafiine-oppsett: Kopier `content` fra `Norsk` til `wiiu/sdcafiine/00050000101C9500/Norsk/` på SD-kortet. Velg Norsk i SDCafiine. `rules.txt` er bare for Cemu. Konsollinstallasjonen er ikke testet. [SDCafiines mappeoppsett](https://github.com/wiiu-env/sdcafiine_plugin/blob/main/README.md).

## Kontroller og fjern

Kontroller at meny, gjenstandsbeskrivelse og dialog er på norsk, og at æ, ø, å, knappeikoner og valg vises riktig. Arkivkontroll erstatter ikke en spilltest.

ZIP-filene kan kontrolleres med `SHA256SUMS.txt` (på Linux: `sha256sum -c SHA256SUMS.txt` fra mappen med begge ZIP-er).

I emulator: Slå av modden eller fjern `Norsk`-mappen. På konsoll: Fjern bare denne moddens filer, ikke andre modder.
