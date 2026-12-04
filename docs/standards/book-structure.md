# Felles standard for bokstruktur og fasit

**Status:** Felles arbeidsstandard for alle matematikkbøker.  
**Omfang:** R-matte, T-matte, ungdomstrinnet og nye bokprosjekter.  
**Eierskap:** Denne filen er autoritativ. Bok-repositorier skal lenke hit og bare dokumentere reelle, begrunnede avvik lokalt.

## 1. Grunnhierarki

Alle bøker skal ha en tydelig og forutsigbar struktur:

**Hjem → fag/bok → kapitteloversikt → kapittel → delkapittel/tema → teori, eksempler og oppgaver.**

- Hvert kapittel skal ha en egen mappe.
- Hvert kapittel skal ha en `index.md` som fungerer som kapittelinngang.
- Kapittelinngangen skal inneholde tittel, kort introduksjon, læringsmål og lenker til delkapitlene.
- Hvert delkapittel/tema som skal være et eget navigasjonspunkt, skal ha sin egen Markdown-fil.
- Navigasjonen skal følge faglig rekkefølge og bruke samme hierarki gjennom hele boka.
- Fasit, kapitteloppsummering, prøveforberedelse og andre større ressurser skal være egne sider bare når de har en tydelig selvstendig funksjon.
- Ikke samle et helt kapittel i én monolittisk Markdown-fil når boka ellers bruker separate delkapittelsider.
- Ikke opprett separate elev- og lærerhefter som standard. Boka skal være én integrert bok med kontrollert tilgang til lærer-/fasitstoff.

## 2. Standardrekkefølge i et delkapittel

Bruk følgende rekkefølge når den passer fagstoffet:

1. Kort introduksjon og læringsmål ved behov.
2. Teori, begreper og definisjoner.
3. Regler og formler.
4. Gjennomarbeidede eksempler.
5. Elevoppgaver som bygger på stoffet.
6. Fasit/løsningsforslag knyttet til oppgavene, etter regelen i kapittel 3.

Ikke press inn elementer som ikke har en faglig funksjon. Oppgaver skal ikke kreve metoder som ennå ikke er introdusert, med mindre oppgaven uttrykkelig er repetisjon eller utfordring.

## 3. Fasit – bindende hovedregel

**Standardplassering: Fasit skal stå rett etter oppgaven den hører til, i en egen skjult/sammenleggbar fasitboks.**

- Bruk en sammenleggbar boks, for eksempel `??? note "Fasit – 2.3.4"`, rett etter den aktuelle oppgaven.
- Fasitboksen skal ha nøyaktig samme oppgave-ID som oppgaven.
- Fasit skal ikke stå før oppgaven, blandes inn i oppgaveteksten eller vises åpent som standard.
- Vis tilstrekkelig metode og mellomregning når oppgaven krever utregning, begrunnelse eller bevis. Et rent sluttresultat er bare tilstrekkelig når oppgaven faktisk tester et kort svar.
- Deloppgavene i fasiten skal følge samme rekkefølge og bokstavmerking som oppgaven.
- Endelige svar skal formateres etter felles designstandard.
- Ikke flytt fasit til en annen side eller et annet delkapittel uten en dokumentert pedagogisk grunn.

### Tillatt unntak: samlet fasit for et helt oppgavesett

For et bevisst blandet oppgavesett, en kapittelprøve eller en oppgavesamling der eleven først skal løse hele settet uten å møte fasiten underveis, kan fasiten samles på en egen side eller i en tydelig avsluttende fasitdel.

Da gjelder alle disse kravene:

- Fasitdelen kommer etter samtlige oppgaver i det aktuelle settet.
- Fasit følger oppgavenes nummerering og rekkefølge, eventuelt gruppert etter de nivåene som er brukt i oppgavesettet.
- Hver fasit har entydig oppgave-ID.
- Det skal være tydelig for eleven hvor oppgavesettet slutter og fasiten begynner.
- Unntaket skal brukes konsekvent for hele det aktuelle settet, ikke blandes tilfeldig med inline-fasit.

En separat fasitside for et helt kapittel er ikke automatisk standard bare fordi den er enkel å produsere. Velg den bare når kapittelets oppgaver er utformet som et samlet sett, eller når det er et bevisst redaksjonelt valg.

## 4. Oppgaver og nummerering

- Hver oppgave skal ha én stabil og entydig ID i formatet som bokas nummereringssystem bruker, normalt `kapittel.delkapittel.løpenummer`.
- Oppgavenummer skal være unike innenfor boka og samsvare med fasit, figurer, interne lenker og oppgaveoversikter.
- Deloppgaver skal stå på hver sin linje med bokstavmerking (`a)`, `b)`, `c)`).
- Oppgaver rett etter teori skal primært teste det aktuelle delkapittelet.
- Blandede oppgavesett skal komme etter at relevante metoder er introdusert, og skal kreve at eleven velger metode selv.
- Ikke endre oppgavenummer eller ID-er ved ren flytting, oppdeling eller omstrukturering.

## 5. Navigasjon og filstruktur

- Navigasjonspunkter skal peke til faktiske Markdown-filer, ikke til ankre eller dupliserte mål.
- Kapitteloversikten skal gi enkel vei til alle delkapitler og tilbake til kapittelet.
- Oppdater kapittelindeks, overordnet kapitteloversikt, internlenker og navigasjonskonfigurasjon samtidig når strukturen endres.
- Ikke la foreldreløse sider, døde lenker eller uforklarte nummerhull bli stående.
- Filnavn, sidetitler, navigasjonstekst og nummerering skal samsvare.

### 5.1 Høyre innholdsfortegnelse på en side

Høyre innholdsfortegnelse (sideinnhold/TOC) skal vise delkapitlets faglige struktur, ikke være en liste over hver enkelt oppgave eller fasit.

- Bruk vanlige Markdown-overskrifter for faglige seksjoner, for eksempel teori, eksempler, oppgaver og oppsummering.
- Samle oppgaveboksene under én overskrift, normalt `## Oppgaver` eller en tilsvarende faglig overskrift.
- Oppgaver skal skrives som admonitions, for eksempel `!!! question "Oppgave 2.3.4 – …"`, ikke som Markdown-overskrifter (`#`, `##`, `###`).
- Fasit skal stå rett etter oppgaven i en skjult/sammenleggbar `??? note "Fasit – oppgave 2.3.4"`-boks. Fasitbokser skal ikke opprettes som overskrifter.
- Ikke bruk overskriftsnivåer for å få oppgavenummer eller fasit inn i høyre innholdsfortegnelse.
- Høyre innholdsfortegnelse skal normalt vise overskriftsnivåene 2–3. Den skal ikke vise individuelle oppgavenummer, deloppgaver eller fasittitler.
- Kontroller den ferdigbygde siden: høyre innholdsfortegnelse skal ha en samlet inngang til oppgaveseksjonen, mens oppgaver og fasiter finnes i selve siden.

## 6. Bevaring ved strukturendringer

- Bevar teori, eksempler, oppgaver, fasiter, figurer, oppgavenumre og ID-er.
- Oppdeling eller flytting er en strukturell endring, ikke en anledning til å skrive om eller regenerere faginnhold.
- Før endring: kartlegg kildefiler, lenker, oppgavenumre og fasiter.
- Etter endring: kontroller at alt innhold finnes nøyaktig én gang, at alle fasiter fortsatt peker til riktig oppgave, og at alle lenker og navigasjonspunkter virker.
- Hvis innhold ser ut til å mangle, stopp og rapporter det. Ikke fyll inn ved å gjenskape hele kapitler.

## 7. Utskrift og digital visning

- Nettversjon og utskriftsversjon skal inneholde samme faglige innhold.
- Skjult fasit skal være tilgjengelig i digital visning og kunne skrives ut separat eller inkluderes bevisst i lærer-/fasitutskrift.
- Elevutskrift skal kunne lages uten fasit.
- Ved utskrift skal oppgaver ha tilstrekkelig arbeidsplass, og figurer, formler, nummerering og overskrifter skal være lesbare.
- Kontroller at sammenleggbare fasitbokser ikke forsvinner eller blir feilaktig åpne/lukkede i PDF.

## 8. Kontroll før levering

Kontroller alltid:

1. At kapittel- og delkapittelstrukturen følger hierarkiet.
2. At hver oppgave har riktig og unik ID.
3. At hver oppgave har fasit på riktig sted, eller at et dokumentert unntak for samlet fasit gjelder.
4. At fasitens ID, deloppgaver, svar og metode samsvarer med oppgaven.
5. At navigasjon, filstier, interne lenker og oppgaveoversikter peker riktig.
6. At innhold ikke er mistet eller duplisert ved flytting.
7. At nettvisning og utskrift viser oppgaver og fasit på tilsiktet måte.

Automatiske kontroller skal brukes der det er mulig, men erstatter ikke matematisk, pedagogisk og visuell kontroll.

## 9. Forrang og avvik

- Denne filen styrer felles bokstruktur og plassering av fasit.
- `pedagogy.md`, `design.md`, `quality.md` og `visualization.md` utfyller standarden på sine områder.
- Bokspesifikke dokumenter kan presisere faglige valg, men kan ikke stille en motstridende regel om struktur eller fasit uten å dokumentere et eksplisitt unntak.
- Et avvik skal beskrive hva som avviker, hvorfor det er nødvendig, hvilke kapitler/oppgavesett det gjelder, og hvordan det kontrolleres.
- Nye bok-repositorier skal lenke til denne standarden i sine prosjektinstrukser. Ikke kopier og vedlikehold en uavhengig versjon uten en bevisst beslutning.


## 10. Fast avslutning på hvert kapittel

Hvert kapittel skal avsluttes med fire egne, tydelig navngitte deler i denne faste rekkefølgen:

1. **Blandede oppgaver** – oppgaver på tvers av hele kapittelet. Eleven skal selv velge metode og kombinere begreper og ferdigheter fra flere delkapitler.
2. **Kapittelprøve** – et sammenhengende prøvesett som dekker kapittelets læringsmål og gir eleven realistisk trening til skriftlig vurdering.
3. **Forberedelse til muntlig** – en egen del som trener eleven i å forklare begreper, regler, framgangsmåter og sammenhenger med egne ord, vise eksempler, tolke resultater og svare på oppfølgingsspørsmål. Denne delen er obligatorisk og må ikke utelates.
4. **Formeloversikt** – kapittelets sentrale formler, regler, definisjoner, vilkår og notasjon samlet til repetisjon. Formeloversikten skal være siste del av kapittelet.

Rekkefølgen er bindende for alle kapitler og bokprosjekter. Alle fire delene skal være egne sider og egne navigasjonspunkter i kapittelstrukturen. Ikke legg oppsummering, fasit eller andre egne navigasjonspunkter mellom disse fire delene. En kort oppsummering kan integreres i formeloversikten, men skal ikke erstatte noen av de fire delene.

Blandede oppgaver skal dekke hele kapittelet, ikke bare siste delkapittel. Kapittelprøven skal ha tydelig oppgaveinndeling og oppgavene skal dekke læringsmålene. Muntlig forberedelse skal inneholde konkrete muntlige spørsmål/oppgaver og kjennetegn på gode forklaringer. Formeloversikten skal være faglig kontrollert og angi nødvendige betingelser og begrensninger.

### 10.1 Programmering i et matematikkapittel

- Programmeringsdelen skal hete **Programmering** – ikke «Programmering med løkker», «Programmering og …» eller et kapittelspesifikt undertema som sidetittel/navigasjonspunkt.
- Programmering er et delkapittel i det aktuelle matematikkapittelet, ikke en løs generell introduksjon til Python.
- Oppgavene skal bruke programmering til å løse, undersøke eller kontrollere matematiske problemer som er behandlet i hele kapittelet.
- Programmeringsoppgavene skal trekke på kapittelets egne begreper, metoder og representasjoner. Eksempler kan være å beregne, utforske mønstre, teste hypoteser, undersøke parameterverdier, lage tabeller eller kontrollere matematiske resultater.
- Lær eleven den nødvendige programmeringssyntaksen gjennom korte, relevante eksempler. Ikke la programmeringssyntaksen overskygge det matematiske målet.
- Oppgavene skal be eleven både forstå/endre kode og skrive egne programmer. Oppgi forventet resultat eller kontrollmulighet der det er pedagogisk nyttig.
- Programmeringsdelen skal plasseres blant kapittelets faglige delkapitler. Den skal ikke erstatte de fire obligatoriske avslutningsdelene i punkt 10.

## 11. Faglig og visuell framstilling

- Når en matematisk sammenheng kan vises geometrisk eller grafisk, bruk en korrekt, lesbar figur i tillegg til forklaring og formel.
- Forklar formler med ord: hva symbolene betyr, hvordan uttrykket beskriver mønsteret/sammenhengen, og hvorfor det virker. Ikke presenter formelen alene som erstatning for forklaring.
- Figurtall skal introduseres med konkrete figurer av de første trinnene, deretter beskrives mønsteret med ord og en generell formel. Oppgaver om figurtall skal ha relevante figurer, ikke bare tekst som ber eleven forestille seg mønsteret.
- Kvadratsetningene skal ha geometriske/grafiske bevis som viser arealene/leddene. Bevisene skal dekke alle tre kvadratsetningene og forklare hvordan delarealene gir uttrykkene.
- Fullstendig kvadrat skal undervises eksplisitt med visuell eller geometrisk forklaring, trinnvis algebraisk metode og gjennomarbeidet eksempel.
- Ved introduksjon av funksjoner og ved funksjonsoppgaver skal det være en tilhørende tegning/graf når den er faglig relevant. Funksjonsuttrykk, verditabell og graf skal knyttes sammen.
- For T-matte gjelder i denne boka at naturlige tall skrives som \(\\mathbb N=\\{1,2,3,\\ldots\\}\\). Ikke bruk \(\\mathbb N_0\) eller notasjon for naturlige tall som inkluderer null; skriv null separat når det trengs.
- Før levering skal visuelle forklaringer kontrolleres for matematisk korrekthet, lesbarhet, samsvar med tekst/formler og at de faktisk støtter forståelsen.
