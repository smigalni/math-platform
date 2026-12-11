# Første kildeinventar – R1

- **Status:** Foreløpig kartlegging – ikke komplett
- **Dato:** 11. desember 2026
- **Formål:** Finne eksisterende R1-oppgaver og kilder før import til oppgavebanken
- **Ingen kildefiler er flyttet eller endret.**

## 1. R1-kilder i `smigalni/matte`

### Kapittel 2 – grenseverdier og kontinuitet

Katalogen `docs/r1/grenseverdier/` inneholder 15 Markdown-filer:

- `anvendelser.md`
- `blandede-oppgaver.md`
- `delkapittel-2-1.md`
- `delkapittel-2-2.md`
- `delkapittel-2-3.md`
- `delkapittel-2-4.md`
- `delkapittel-2-5.md`
- `delkapittel-2-6.md`
- `fordypning-asymptoter.md`
- `formeloversikt.md`
- `index.md`
- `kapittelprove.md`
- `lure-oppgaver.md`
- `muntlig-forberedelse.md`
- `programmering.md`

Første kandidater for katalogisering:

- Oppgave 2.6.3–2.6.5 i `delkapittel-2-6.md`.
- Oppgave 2.8.1 og videre i `blandede-oppgaver.md`.
- Oppgave 2.12.1 og videre i `kapittelprove.md`.

### Kapittel 3 – derivasjon

Katalogen `docs/r1/derivasjon/` inneholder 7 Markdown-filer:

- `blandede-oppgaver.md`
- `definisjonen-av-deriverte.md`
- `deriverbarhet.md`
- `formeloversikt.md`
- `kapittelprove.md`
- `muntlig-forberedelse.md`
- `numerisk-derivasjon.md`

Første kandidater for katalogisering:

- Oppgave 3.9.1 og 3.9.2 i `blandede-oppgaver.md` – blant annet produkt-/kjerneregel og brøkregel med logaritmer.
- Senere oppgaver i samme fil som kombinerer eksponentialfunksjoner, brøkregel og funksjonsanalyse.
- Oppgavene i `kapittelprove.md`.

### Felles R1/S1-kilder brukt av R1

Disse filene ligger under `docs/felles/` og skal registreres som felles kilde, ikke kopieres inn i R1:

- `vekstfart-og-tangent.md`
- `derivasjon/vanlige-derivasjonsregler.md`
- `derivasjon/kjerneregelen.md`
- `derivasjon/produkt-og-kvotientregelen.md`
- `derivasjon/programmering.md`

**Foreløpig repo-inventar:** 27 relevante Markdown-filer på tvers av R1- og fellesområdene. Dette er et filinventar, ikke et opptalt antall individuelle oppgaver.

## 2. R1-materiale funnet i Library

Følgende filer er funnet i brukerens filbibliotek. De er kilder som må registreres før oppgaver trekkes ut. De skal ikke automatisk regnes som frie eller godkjente.

### Løsningssamlinger

- `Fullstendig løsning R1-1 (2).pdf`
- `Fullstendig løsning R1-2 (2).pdf`
- `Fullstendig løsning R1-3 (4).pdf`

Disse ser ut til å være komplette løsningssamlinger til R1-kapitler. OCR-/tekstuttrekket varierer i kvalitet; PDF-sider må inspiseres visuelt når tekst eller matematisk notasjon er uklar.

### Kapittel 1 – potenser og logaritmer

- `Elev5_R1_Kapittel1_Elevhefte_review.pdf`
- `Elev5_R1_Kapittel1_Elevhefte_review_v2.pdf`
- `Elev5_R1_Kapittel1_Elevhefte_review(1).pdf`
- `Elev5_R1_Kapittel1_Laererveiledning_review.pdf`
- `Elev5_R1_Kapittel1_Laererveiledning_review_v2.pdf`

Dette er elevhefter og lærerveiledninger med oppgaver om potenser, røtter, logaritmer, eksponentiallikninger og modellering. Filnavn og innhold viser at materialet er tilpasset en bestemt elev. Oppgaveinnhold kan vurderes for generell gjenbruk, men elevopplysninger og individuell historikk skal holdes utenfor den felles oppgavebanken.

Filene med ulike versjonsnavn skal sammenlignes før eventuell deduplisering. Ikke anta at de er identiske.

### Kapittel 3 – Lesson Kit LK-R1-3-01

- `01-Elevark.pdf`
- `01-Elevark(1).pdf`
- `02-Laererveiledning.pdf`
- `02-Laererveiledning(1).pdf`

Dette er elevark og lærerveiledninger for en 60-minutters R1-økt om deriverbarhet, definisjonen av den deriverte og matematisk problemløsing. Det finnes flere versjoner av elevark og lærerveiledning. Sammenlign dem før du velger én autoritativ versjon.

## 3. Foreløpig rettighets- og personvernmerking

Ingen av Library-filene er rettighetsklarert gjennom denne kartleggingen.

- Løsningssamlinger og materiale fra lærebøker/forlag skal ha rettighetsstatus **ukjent / må avklares** inntil lisens eller tillatelse er dokumentert.
- Lærerproduserte Lesson Kits skal registreres med oppgitt opphavsperson og tillatt bruk. Mottak eller intern bruk dokumenterer ikke automatisk rett til kommersiell distribusjon.
- Elevtilpassede dokumenter skal først gjennom en separasjon der generelle oppgaver skilles fra elevspesifikke observasjoner og personopplysninger.
- Originalfilen beholdes uendret. En eventuell anonymisert/generalisert oppgave blir en egen avledet versjon med kildehenvisning.

## 4. Kvalitetsfunn fra første stikkprøve

### Må flagges før bruk

**R1 oppgave 3.9.3** i `docs/r1/derivasjon/blandede-oppgaver.md` har en inkonsistent fasit:

- Mellomregningen gir \(a=1\) og \(b=1\).
- Sluttlinjen oppgir likevel \(f(x)=\frac32x^3+\frac12x^2-x+2\).
- Disse opplysningene stemmer ikke overens. Gitt de fire opplysningene i oppgaven er korrekt funksjon \(f(x)=x^3+x^2-x+2\). Oppgaven må settes på kontrolliste; kilderepoet skal rettes gjennom en egen, målrettet endring etter faglig kontroll.

Oppgaven skal ikke få status **Fasit kontrollert** før dette er rettet og verifisert.

### Undervisningsobservasjon – ikke en faglig feil

**R1 oppgave 2.6.4** i `docs/r1/grenseverdier/delkapittel-2-6.md` undersøker hvorfor \(x=2\) ikke gir en vertikal asymptote for \((x^2-4)/(x-2)\). Oppgaven er prøvd i undervisning, og eleven strevde betydelig med å skille et hull fra en vertikal asymptote.

Registrer dette som en undervisningserfaring og et behov for forkunnskaper/støtte. Det er ikke i seg selv grunnlag for å forkaste oppgaven.


## 6. Oppgaver som finnes i tidligere chatter og undervisningshistorikk

**Viktig:** Oppgaveinventaret skal ikke begrenses til repoer og opplastede filer. Tidligere ChatGPT-samtaler, undervisningsopplegg og oppgaver som bare er bevart i samtalehistorikk/minnekontekst, er også kilder som må kartlegges. De skal få samme stabile ID-, kilde-, kvalitets- og rettighetsbehandling som øvrige oppgaver. Samtalehistorikk er proveniens, ikke automatisk dokumentasjon på at en oppgave er original eller rettighetsklarert.

### R1 Algebra 3 – Algebraisk problemløsing: Tre ferdighetsprogresjoner

- **Kildenavn:** `R1 Algebra 3 – Algebraisk problemløsing: Tre ferdighetsprogresjoner`
- **Kortnavn:** `R1 Algebra 3`
- **Opprettet i samtale:** 3. desember 2026
- **Kildetype:** Chat-generert undervisningssett; oppgaveordlyd er delvis bevart i samtalehistorikken.
- **Fag/nivå:** R1. Skal holdes adskilt fra Elev 5 sitt T-matte-materiale og elevprofil.
- **Pedagogisk struktur:** Tre ferdighetsprogresjoner med logaritme-/eksponentiallikninger, potensregler/faktorisering og nullproduktregelen/logaritmer. Oppgavene ble blandet slik at eleven måtte velge metode selv.
- **Begrensning:** Den opprinnelige fullstendige teksten til alle progresjonstrinn er ikke gjenfunnet i den tilgjengelige samtalekonteksten. Ikke konstruer manglende originaloppgaver og presenter dem som originalsettet. Registrer kjente oppgaver nedenfor som gjenfunne poster; merk manglende deler som må gjenopprettes.

#### Gjenfunnet 30-minutters oppgavesett fra 3. desember

Disse åtte oppgavene er eksplisitt bevart i samtalehistorikken. De skal registreres som separate oppgaver med kildepeker til samtalen og kobles til samlingen `R1 Algebra 3`.

1. ((2x-6)(x+3)=0). Fasit: (x=3) eller (x=-3).
2. (2^x+2^{x+1}=24). Fasit: (x=3).
3. ((\lg x-\lg 2)(x-5)=0). Fasit: (x=2) eller (x=5).
4. (3x+2\ln 5=5x+\ln 5). Fasit: (x=\frac{\ln 5}{2}).
5. (3^x+3^{x+1}+3^{x+2}=117). Fasit: (x=2).
6. ((\lg x-\lg 3)\lg(x-3)=0). Fasit: (x=9).
7. ((2x-1)\ln 2=(x+2)\ln 2+3). Fasit: (x=2+\frac{3}{\ln 2}).
8. (2^x+2^{x+1}+2^{x+2}=56). Fasit: (x=3).

Fasitene er hentet fra tidligere assistentutdata og er ikke automatisk pålitelige. Ved ny kontroll ble to feil i de tidligere oppgitte svarene oppdaget og korrigert her: oppgave 6 har fasit \(x=4\), ikke 9, og oppgave 7 har fasit \(x=3+3/\ln 2\), ikke \(2+3/\ln 2\). Oppgave 6 viser særlig hvorfor definisjonsmengden må kontrolleres: \(x=3\) forkastes fordi \(\lg(x-3)\) ikke er definert. Alle åtte oppgaver må gjennom full kontroll før status **Fasit kontrollert**.

#### Andre R1-algebraoppgaver bevart fra undervisningshistorikk

Fra undervisning 2. desember 2026 er følgende konkrete oppgave gjenfunnet:

- (2^{x+1}+2^{x-1}=20). Eleven klarte ikke oppgaven selvstendig. Dette er en R1-oppgave knyttet til Elev 7, ikke Elev 5 T-matte.

Samtalehistorikken omtaler også en forenklet ligning og en forkledd andregradsligning som krevde variabelskifte. Full oppgavetekst er ikke bevart i gjenfunnet kontekst. Disse skal føres som **ufullstendig kildepost / må gjenopprettes**, ikke rekonstrueres som om ordlyden var kjent.

#### Senere R1-oppgaver for Elev 7 – chat-genererte øvingsoppgaver

Disse oppgavene ble brukt eller diskutert i undervisningen 8.–10. desember. De skal bevares som egne oppgaveposter, med kildekategori **AI-generert i chat / individuell øving**, og uten å blande elevens mestringsnotater inn i den generelle oppgaveteksten:

- ((\ln x)^2-\ln x=6).
- ((\ln x)^2-3\ln x-4=0).
- (2^x+2^{x+1}+2^{x+2}=56) (samme matematiske oppgave som oppgave 8 over; dedupliser som én oppgave med flere bruks-/forsøkshendelser).
- (\frac{1}{x-1}+\frac{1}{x+1}=1).
- (\lg(x-3)=0).
- (f(x)=x^3-9x^2+18x): faktoriser, finn nullpunkter og analyser ekstremalpunkter.
- (f(x)=x^3-6x^2+9x,; x\in[0,4]): undersøk hvor vekstfarten er størst/minst.
- (f(x)=x^3-3x): finn horisontale tangenter.
- (f(x)=x^2), tangent(er) gjennom punktet ((1,-3)).
- (f(x)=\ln(x-3)): undersøk vertikal asymptote.
- (h(x)=\frac{x^2-4}{x-2}): undersøk om (x=2) er vertikal asymptote eller et hull.
- (f(x)=\ln x): finn tangentlikningen ved (x=e).
- (f(x)=xe^{-x}): deriver og velg riktig rekkefølge på reglene.
- (f(x)=\ln(ax+1)): bestem (a) slik at tangenten har stigningstall 2 ved (x=1). Oppgaven er problematisk slik den står: kravet gir (a=-2), men da er logaritmeargumentet negativt ved (x=1). Merk oppgaven for faglig gjennomgang; ikke godkjenn den ukritisk.
- (f(x)=x^3+ax^2+3x): finn parameteren (a) når (x=1) er et stasjonært punkt.
- (f(x)=x^3-6x^2+8x): funksjonsanalyse og faktoriserings-/ekstremalpunktarbeid.

Listen er et første uttrekk, ikke en garanti for at alle tidligere R1-chatoppgaver er funnet. Fortsett søket i samtalehistorikken før inventaret merkes komplett.

### Elevobservasjoner holdes separat

At Elev 7 ikke klarte oppgavene i R1 Algebra 3, heller ikke med hint, er en elev-/undervisningsobservasjon. Den skal lagres i elevprofil eller undervisningslogg, ikke som del av den generelle oppgaveteksten. Det samme gjelder vansker med faktorisering, logaritmer, brøkregning og metodevalg.

## 7. Neste inventarsteg

1. Registrer alle kildefiler med filnavn, eier, versjon, rettighetsstatus og stabil filreferanse.
2. Sammenlign versjonsparene i Lesson Kit og kapittel 1-materialet.
3. Finn og kartlegg øvrige opplastede R1-prøver, eksamensoppgaver og lærermaterialer.
4. Trekk ut oppgaver som egne poster med stabile ID-er og kildeanker.
5. Kontroller fasit og full løsningsmetode før status 2.
6. Hold elevhistorikk, elevhefter og generelle oppgaveposter adskilt.
7. Ikke flytt, slett, gi nytt navn eller overskriv noen originalfiler under inventaret.
