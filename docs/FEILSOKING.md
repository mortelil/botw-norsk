# Feilsøking

## Teksten er engelsk

Velg **English (UK) / EUen**, aktiver Norsk og start spillet på nytt. I Cemu: bruk europeisk spillutgave med engelsk konsollspråk. Den gamle v0.1.0-modden erstatter USen; de nye v0.2.0-pakkene erstatter EUen.

Sjekk riktig sti:

- Switch-emulator: `Norsk/romfs/Pack/Bootup_EUen.pack` under spillets modmappe.
- Cemu: `graphicPacks/Norsk/content/Pack/Bootup_EUen.pack`, med `rules.txt` direkte i `Norsk`.

## Cemu viser ikke modden

Bruk Wii U/Cemu-ZIP-en, pakk den ut og unngå en ekstra mappenivå rundt `Norsk`. Pakken gjelder europeisk BOTW (`00050000101C9500`). Start Cemu på nytt.

## Krasj, manglende tekst eller feil knapper

Slå av andre tekstmodder og gammel USen-mod. Bruk Switch 1.9.0 for Switch-pakken. Wii U-pakken er bygget fra den leverte oppdateringsfila for 1.5.0 (v208), men er ikke spilltestet. Slå den av hvis problemer oppstår, og oppgi hvilken spillversjon og hvilke tillegg du bruker.

## Teksten er avkuttet

Noter meny eller figur og ordene rundt bruddet. Meld gjerne fra med skjermbilde og hvilken av de to pakkene som brukes.

## Byggeprogrammet avviser originalfilen

Det godtar bare gjennomgåtte originalavtrykk. Ikke fjern versjonskontrollen; en ny fil må først kontrolleres for tekst-ID-er, markører og plattform. Spilleren trenger ikke bygge selv med v0.2.0-ZIP-ene.

[Meld feil](https://github.com/mortelil/botw-norsk/issues/new/choose). Oppgi pakke, emulator, spillversjon og reproduksjonstrinn. Ikke legg ved originalressurser.
