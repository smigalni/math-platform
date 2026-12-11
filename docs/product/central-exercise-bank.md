# Sentral oppgavebank – produkt- og dataspesifikasjon

- **Status:** Arbeidsgrunnlag for R1-pilot
- **Dato:** 11. desember 2026
- **Eier:** MathPlatform (felles metadata, søk og kvalitetsregler)
- **Faglig kildeeier:** Det enkelte bokrepo, i første pilot `smigalni/matte` (R1)

## 1. Formål

Bygge én sentral, søkbar oppgavebank som gjør det mulig for læreren å finne igjen gode, kontrollerte oppgaver på sekunder – også midt i en undervisningstime.

Oppgavebanken skal bevare originalmaterialet, gjøre kvalitet og proveniens synlig og gjøre det enkelt å sette sammen undervisningssamlinger. AI skal fylle dokumenterte hull i banken, ikke erstatte eksisterende kvalitetssikrede oppgaver.

Dette er et fundament for Teacher Studio, ikke en ny parallell bok eller et nytt repo for faginnhold.

## 2. Arkitektur og eierskap

Vi viderefører den vedtatte hybridmodellen:

- **MathPlatform** eier felles metadataformat, kvalitetsregler, søk, arbeidsflyt og eventuelle gjenbrukbare verktøy.
- **Bokrepoene** eier oppgavetekst, fasit, figurer, faglig kontekst og publisering for sitt fag.
- **Originalarkivet** bevarer kildematerialet fra lærere, skoler, prøver og andre kilder. Originaler skal ikke redigeres eller erstattes.
- **Undervisningssamlinger** peker på stabile oppgave-ID-er og lagrer rekkefølge, tidsbruk og lærerens erfaringer. De skal ikke kopiere eller eie oppgavens autoritative tekst.

Oppgavebanken er dermed en sentral katalog over oppgaver og kilder, ikke en ny kopi av alle bokfilene. Søk skal kunne finne oppgaver på tvers av R1, T-matte og andre fag uten å blande faginnhold eller elevhistorikk.

Ingen filer flyttes eller overskrives som del av første fase. Eksisterende kildestier og versjoner registreres først.

## 3. Tre lag

### 3.1 Originalarkiv

For hver kilde registreres:

- original fil eller stabil referanse til filen
- opprinnelig filnavn og format
- kilde/eier, dato og eventuell prøve-/skolekontekst
- kontrollsum eller versjonsreferanse når tilgjengelig
- rettighetsstatus og dokumentasjon på tillatt bruk
- eventuelle begrensninger på intern bruk, redigering, kommersiell bruk og distribusjon

Originalen bevares uendret. OCR, transkripsjon, oppmerking og forbedring lagres som avledede versjoner med tydelig kobling til originalen.

### 3.2 Strukturert oppgavebank

Hver oppgave får en stabil ID og egne metadata. Oppgavetekst, fasit og figurer kan ligge i kildeeierens repo eller originalarkivet; katalogen peker til riktig versjon.

### 3.3 Undervisningssamlinger

En samling består av oppgave-ID-er i valgt rekkefølge, eventuelt med tidsramme, mål, lærerkommentar og separat fasitvisning. En samling kan være:

- en planlagt undervisningsøkt
- en repetisjonsserie for et bestemt ferdighetsbehov
- et utprøvd oppgavesett
- en favorittsamling med dokumentert erfaring

Samlingen lagrer referanser, ikke kopier av oppgavene. Når en oppgaveversjon endres, skal samlingen vise hvilken versjon den opprinnelig brukte.

## 4. Datamodell for en oppgave

Minimumsfelter:

| Felt | Beskrivelse |
|---|---|
| `task_id` | Stabil, unik ID, f.eks. `R1-2.6.4` |
| `subject` | Fag og nivå, f.eks. R1 eller 1T |
| `chapter` | Kapittelnummer og navn |
| `topic` | Tema og deltema |
| `skills` | Ferdigheter/metoder oppgaven faktisk tester |
| `difficulty` | Veiledende nivå med dokumentert skala |
| `prompt_ref` | Autoritativ kilde, filsti og oppgaveanker/nummer |
| `solution_ref` | Fasit og fullstendig løsningsmetode |
| `figure_refs` | Figurer, grafer og andre vedlegg |
| `source` | Original kilde, lærer/skole/prøve eller AI-generert |
| `version` | Versjon, kildecommit eller kontrollsum |
| `quality_status` | En av de fem statusene i kapittel 5 |
| `review_log` | Hvem/hva som ble kontrollert, når og med hvilket resultat |
| `common_errors` | Vanlige elevfeil og misoppfatninger |
| `teaching_evidence` | Dato, kontekst, nivå og observasjon fra utprøving |
| `rights` | Lisens, tillatt bruk, kommersiell bruk og distribusjonsvilkår |
| `derived_from` | ID til originaloppgaven hvis dette er en forbedret/tilpasset versjon |

Oppgavetekst, fasit og figur skal ha versjonskobling. Endring av oppgavetekst eller fasit skal ikke overskrive originalen: opprett en ny versjon eller en avledet oppgave med egen ID.

En oppgave kan ha flere tema- og ferdighetsetiketter. Søk må kunne finne oppgaven både via pensumtema og via ferdigheten den trener, for eksempel «faktorisering», «brøkregelen», «definisjonsmengde» eller «skille hull fra vertikal asymptote».

## 5. Kvalitetsstatus og publiseringsregler

Statusene brukes nøyaktig slik:

1. **Ikke kontrollert** – oppgaven er registrert, men faglig kontroll er ikke dokumentert.
2. **Fasit kontrollert** – svar og løsningsmetode er regnet gjennom og kontrollert.
3. **Faglig godkjent** – oppgavetekst, matematikk, løsningsmetode, språk, nivå og forutsetninger er vurdert og godkjent.
4. **Undervisningstestet** – oppgaven er brukt i en faktisk undervisningssituasjon, og erfaringen er registrert. Statusen betyr at den er prøvd, ikke automatisk at den fungerte godt.
5. **Favoritt** – dokumentert positiv erfaring viser at oppgaven fungerer særlig godt i en eller flere tydelig beskrevne undervisningssituasjoner.

Regler:

- Status 1 skal aldri presenteres som kvalitetssikret.
- Status 2 betyr at fasiten er kontrollert, ikke at oppgaven er faglig eller pedagogisk godkjent.
- Standard oppgaveplukking skal prioritere status 3–5, og foretrekke status 4–5 når flere oppgaver passer like godt.
- Status 1–2 kan bare vises som mulige kandidater med tydelig advarsel og lærerens aktive valg.
- Status 5 krever en kort begrunnelse og dokumentert undervisningserfaring; den gis ikke fordi en oppgave ser god ut.
- Hvis en feil oppdages, skal status settes ned eller oppgaven sperres fra anbefaling. Historikken beholdes.
- En endring i oppgavetekst, fasit eller figur utløser ny kontroll av den endrede versjonen.

Oppgavekvalitet og elevmestring er to separate datasett. At én elev ikke klarer en oppgave, gjør ikke automatisk oppgaven dårlig. Det registreres som elevens forsøk og som undervisningserfaring, ikke som en kvalitetsdom alene.

## 6. AI-genererte og forbedrede oppgaver

AI-genererte oppgaver starter alltid med status **Ikke kontrollert**.

Arbeidsflyt:

1. AI lager et utkast med oppgave, fasit og full løsning.
2. Systemet viser tydelig at innholdet er AI-generert og ukontrollert.
3. Lærer eller fagkontrollør kontrollerer matematikk, definisjonsmengde, vilkår, språk, nivå og metode.
4. Kontrollert fasit kan gi status 2.
5. Faglig gjennomgang kan gi status 3.
6. Faktisk utprøving kan gi status 4.
7. Dokumentert god erfaring kan gi status 5.

En forbedret versjon av en originaloppgave lagres separat og peker tilbake til originalen. Originaloppgaven beholdes uendret. AI-generert materiale blir aldri automatisk en del av den offisielle læreboka.

## 7. Rettigheter og kildebruk

Rettigheter er obligatoriske metadata, ikke et fritekstfelt som kan utelates.

Registrer minst:

- hvem som har laget eller eier materialet
- hvor det kommer fra
- eventuell lisens eller skriftlig tillatelse
- om intern undervisningsbruk er tillatt
- om bearbeiding er tillatt
- om kommersiell bruk og videre distribusjon er tillatt

Ukjent rettighetsstatus betyr at oppgaven ikke kan publiseres, selges eller distribueres kommersielt. Materiale fra lærere, skoler og prøver skal ikke behandles som fritt tilgjengelig bare fordi det er mottatt eller brukt i undervisning. Avklar rettigheter før kommersiell bruk eller deling.

## 8. Rask oppgaveplukking under undervisning

Når læreren ber om et opplegg, skal systemet:

1. Avklare fag/nivå, tema, tidsramme og ønsket vanskelighetsnivå fra forespørselen.
2. Søke i oppgavebanken før det genererer noe nytt.
3. Filtrere på tema, ferdighet, vanskelighetsgrad, kvalitetsstatus og rettigheter.
4. Velge en kort og hensiktsmessig progresjon – ikke fylle tiden med oppgaver bare for å fylle den.
5. Vise kilde, ID, kvalitet og eventuell usikkerhet for hver valgt oppgave.
6. Holde elevoppgaven og lærerens fasit/løsningsmetode adskilt.
7. Presentere oppgavene én om gangen i elevvisningen.
8. Registrere oppgaveutfall og lærerobservasjon separat fra oppgavens kvalitetsstatus.
9. Etter timen kunne lagre en undervisningssamling og oppdatere dokumentert undervisningserfaring.

Hvis banken ikke har gode nok oppgaver, skal systemet si hva som mangler og eventuelt foreslå et tydelig merket AI-utkast. Det skal ikke late som om et nytt utkast er en kvalitetssikret bankoppgave.

## 9. Første pilot: R1 i `smigalni/matte`

R1 er første pilot fordi repoet allerede inneholder omfattende oppgaver og fasiter.

Første kartlagte kilder:

- `docs/r1/grenseverdier/delkapittel-2-6.md` – teori og oppgaver om asymptoter, blant annet oppgave 2.6.4 om hull kontra vertikal asymptote.
- `docs/r1/grenseverdier/blandede-oppgaver.md` – blandede oppgaver 2.8.1 og videre, gruppert etter vanskelighetsgrad.
- `docs/r1/grenseverdier/kapittelprove.md` – kapittelprøve med oppgaver og fasit.
- `docs/r1/derivasjon/blandede-oppgaver.md` – blandede oppgaver 3.9.1 og videre, inkludert logaritmer, eksponentialfunksjoner, brøkregelen og funksjonsanalyse.
- `docs/r1/derivasjon/kapittelprove.md` – kapittelprøve med oppgaver og fasit.

Dette er en første kartlegging, ikke en fullstendig import eller kvalitetsgodkjenning. Hele R1-materialet skal inventeres før vi hevder at banken er komplett.

### Første konkrete kontrollfunn

- **R1 oppgave 3.9.3** i `docs/r1/derivasjon/blandede-oppgaver.md` har en intern inkonsistens i fasiten. Mellomregningen gir \(a=1\) og \(b=1\), mens den avsluttende funksjonen oppgir andre koeffisienter. Oppgaven skal flagges for retting og ikke gis status 2 eller høyere før fasiten er korrigert og kontrollert.
- **R1 oppgave 2.6.4** om \((x^2-4)/(x-2)\) er brukt i undervisning. En elev strevde betydelig med å skille et hull fra en vertikal asymptote. Dette er en undervisningsobservasjon og et oppfølgingsbehov; det er ikke i seg selv bevis på at oppgaven er faglig feil.

### Pilotens første mål

1. Inventere R1-oppgaver og kilder uten å endre originalfilene.
2. Opprette stabile ID-er og metadata for et avgrenset utvalg.
3. Kontrollere fasit før oppgaver får status 2.
4. Faglig godkjenne et lite utvalg før status 3.
5. Lage én undervisningssamling fra disse oppgavene.
6. Teste søk og én-oppgave-om-gangen-flyten i en faktisk time.
7. Registrere hvilke oppgaver som fungerte, hva som var uklart og hva som må forbedres.

## 10. Avgrensning for første leveranse

Ikke bygg database, innlogging, avansert adaptiv motor eller automatisk elevdiagnostikk nå.

Første leveranse skal være:

- dokumentert datamodell og kvalitetsregler
- inventar over eksisterende R1-kilder
- en liten, manuelt kontrollert R1-katalog med stabile ID-er
- én undervisningssamling som bruker disse ID-ene
- en enkel demonstrasjon av søk, valg, elevvisning og separat lærerfasit

Teknisk lagring og søkegrensesnitt velges etter at vi har sett faktisk datamengde, kildeformater og behov i piloten. Vi skal ikke innføre en database før en filbasert katalog eller eksisterende verktøy er vurdert.

## 11. Akseptansekriterier

Første pilot er vellykket når læreren kan:

1. Søke på R1, kapittel, tema, ferdighet og nivå.
2. Se oppgavens stabile ID, kilde, versjon og kvalitetsstatus.
3. Skille umiddelbart mellom kontrollert oppgave og AI-utkast.
4. Åpne originaloppgaven og fullstendig fasit.
5. Velge flere oppgaver til en undervisningssamling uten å kopiere innholdet.
6. Vise én oppgave om gangen til eleven uten å vise fasit.
7. Registrere elevens resultat uten å endre oppgavens kvalitetsstatus.
8. Finne igjen samlingen og erfaringene etter timen.
9. Se at originaloppgaver ikke er overskrevet, og at rettighetsstatus er kjent før deling.

## 12. Neste beslutningspunkt

Etter R1-inventaret avgjør vi om katalogen bør lagres som YAML/JSON-filer, en liten database eller en annen enkel løsning. Beslutningen skal bygge på antall oppgaver, søkebehov, versjonering, filtilgang og hvordan bokrepoene faktisk publiserer innhold.

Ikke kopier hele oppgavetekster til MathPlatform dersom en stabil kildehenvisning gir samme søkbarhet og sporbarhet. Hvis teknisk søk krever en indeks, skal indeksen være generert eller synkronisert fra autoritative kilder, ikke bli en konkurrerende kilde til sannhet.
