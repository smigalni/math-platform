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

## 5. Neste inventarsteg

1. Registrer alle kildefiler med filnavn, eier, versjon, rettighetsstatus og stabil filreferanse.
2. Sammenlign versjonsparene i Lesson Kit og kapittel 1-materialet.
3. Finn og kartlegg øvrige opplastede R1-prøver, eksamensoppgaver og lærermaterialer.
4. Trekk ut oppgaver som egne poster med stabile ID-er og kildeanker.
5. Kontroller fasit og full løsningsmetode før status 2.
6. Hold elevhistorikk, elevhefter og generelle oppgaveposter adskilt.
7. Ikke flytt, slett, gi nytt navn eller overskriv noen originalfiler under inventaret.
