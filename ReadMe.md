# PetersenDC Status

Et Python-basert statusprogram som samler informasjon fra flere offentlige API-er. Programmet lar brukeren søke etter et sted, hente værdata og se de siste commit-ene fra GitHub-repositoriet.

## Endringer

- **17.11.2026:** Prosjektoppsett med virtuelt miljø (`venv`), keyring og GitHub-repositorium. Opprettet `ApiBase` med `getrequest()` og `getresults()`. Testet med vitse-API.
- **29.11.2026:** `ApiBase` utvidet med støtte for parametere (`params`) og headere (`headers`). Opprettet `kartverket_api.py`, `yr_api.py` og `github_api.py`, med egne dataclasses. Kartverket brukes til å finne koordinater som sendes videre til Yr. GitHub-token hentes sikkert fra keyring. Opprettet `main.py` med meny, while-løkke, input og feilhåndtering.

## Prosjektformål og begrunnelse

Formålet med PetersenDC Status er å utvikle et enkelt Python-program som viser hvordan man kan hente, behandle og presentere informasjon fra forskjellige API-er.

Prosjektet er laget for å demonstrere praktisk bruk av:

- Python og objektorientert programmering.
- API-integrasjon og HTTP-forespørsler.
- Dataclasses for strukturering av data.
- Gjenbruk av kode gjennom arv.
- Feilhåndtering med `try` og `except`.
- Sikker lagring av API-nøkler med keyring.

Jeg valgte dette prosjektet fordi det gir praktisk erfaring med teknologier som brukes i moderne programvareutvikling.

## Arkitektur

Prosjektet er bygget opp med en felles grunnklasse og flere underklasser.

### Filstruktur

| Fil | Funksjon |
|---|---|
| `main.py` | Hovedprogrammet og brukermenyen. |
| `api_base.py` | Felles grunnklasse for API-forespørsler. |
| `kartverket_api.py` | Søker etter stedsnavn og koordinater. |
| `yr_api.py` | Henter værdata fra Yr. |
| `github_api.py` | Henter de siste commit-ene fra GitHub. |
| `requirements.txt` | Oversikt over Python-avhengigheter. |
| `ReadMe.md` | Prosjektdokumentasjon. |

### Hvordan klassene henger sammen

`ApiBase` fungerer som en felles grunnklasse. Underklassene arver funksjonaliteten fra denne klassen.

Dette gjør at man slipper å skrive den samme HTTP-logikken flere ganger.

Hver API-klasse har ansvar for å:

1. Hente data fra sitt eget API.
2. Behandle JSON-responsen.
3. Gjøre informasjonen om til strukturerte Python-objekter ved hjelp av dataclasses.

`main.py` fungerer som programmets inngangspunkt og kobler sammen de forskjellige klassene.

## Beskrivelse av brukte API-er

### Kartverket – Stedsnavn

Kartverket brukes til å søke etter norske stedsnavn.

Programmet bruker resultatet til å finne geografiske koordinater (breddegrad og lengdegrad).

Koordinatene brukes videre av Yr for å hente værvarsel for det aktuelle stedet.

**Begrensninger:**

- Stedsnavnet må kunne finnes i Kartverkets register.
- Et søk kan gi flere treff.
- Programmet bruker første treff i resultatlisten.

Dokumentasjon: https://api.kartverket.no/stedsnavn/

### Yr – MET Norway Locationforecast

Yr brukes til å hente værvarsel basert på koordinatene fra Kartverket.

Programmet sender breddegrad og lengdegrad til MET Norway sitt Locationforecast-API.

API-et krever en identifiserende `User-Agent` i HTTP-headeren.

**Begrensninger:**

- Værvarselet er avhengig av tilgjengelige prognosedata.
- API-et kan være utilgjengelig ved tekniske problemer.
- Koordinatene må være gyldige.

Dokumentasjon: https://api.met.no/weatherapi/locationforecast/2.0/documentation

### GitHub API

GitHub API brukes til å hente de siste commit-ene fra prosjektets GitHub-repositorium.

Programmet henter blant annet:

- Commit SHA (forkortet til syv tegn).
- Commit-melding.
- Dato og tidspunkt for commit.

Repositorium:

https://github.com/Snakkaz/petersendc-status

Programmet bruker et personlig tilgangstoken (Personal Access Token) som hentes fra Windows Keyring gjennom Python-biblioteket `keyring`.

**Rate limits:**

GitHub REST API har normalt en grense på 5 000 forespørsler per time for autentiserte brukere. Uten autentisering er standardgrensen normalt 60 forespørsler per time.

Dokumentasjon: https://docs.github.com/en/rest

## Instruksjoner for API-nøkkelanskaffelse

### GitHub Personal Access Token

For å autentisere mot GitHub kan man opprette et Fine-grained Personal Access Token.

Fremgangsmåte:

1. Logg inn på GitHub.
2. Gå til Settings.
3. Velg Developer settings.
4. Åpne Personal access tokens.
5. Velg Fine-grained tokens.
6. Trykk Generate new token.
7. Velg riktig ressurs-eier.
8. Begrens tilgangen til repositoriet `petersendc-status`.
9. Velg nødvendige rettigheter. For lesing av repository-innhold brukes normalt `Contents: Read-only`.
10. Velg en passende utløpsdato.
11. Opprett tokenet og kopier det.

### Lagring med Keyring

Tokenet lagres i operativsystemets sikre nøkkellager ved hjelp av Python-biblioteket `keyring`.

Eksempel på lagring:

```python
import keyring

keyring.set_password(
    "petersendc-status",
    "github",
    "DITT_TOKEN"
)
```

Henting av token:

```python
token = keyring.get_password(
    "petersendc-status",
    "github"
)
```

**Hvorfor ikke lagre nøkkelen i kildekoden?**

API-nøkler og tilgangstokener skal ikke ligge direkte i Python-filer eller publiseres på GitHub.

Hvis en nøkkel publiseres offentlig, kan andre potensielt misbruke tilgangen. Keyring gjør det mulig å lagre hemmelig informasjon separat fra prosjektets kildekode.

## API-parameterdokumentasjon

| API | Parametere | Beskrivelse |
|---|---|---|
| Kartverket | Stedsnavn | Søke etter geografisk sted. |
| Yr | `lat`, `lon` | Geografiske koordinater. |
| GitHub | `per_page` | Antall commits som returneres. |

Eksempel på GitHub-forespørsel:

```python
GithubApi(
    "https://api.github.com/repos/Snakkaz/petersendc-status/commits",
    params={"per_page": 5},
    headers={"Authorization": f"Bearer {token}"}
)
```

## Dokumentasjon for API-responsformat

API-ene returnerer data i JSON-format.

### Kartverket

Returnerer en liste med treff som inneholder informasjon om geografiske steder.

Programmet bruker koordinatene fra det første treffet.

### Yr

Returnerer en JSON-struktur med værprognoser.

Programmet bruker værdataene til å presentere informasjon om været for det valgte stedet.

### GitHub

GitHub returnerer en liste med commit-objekter.

Eksempel på feltene som brukes:

```json
{
  "sha": "123456789abcdef",
  "commit": {
    "message": "Oppdatering av prosjektet",
    "author": {
      "date": "2026-11-29T12:00:00Z"
    }
  }
}
```

Programmet behandler dette til en `Commit`-dataclass med feltene:

- `sha`: Forkortet commit-identifikator.
- `melding`: Beskrivelse av endringen.
- `dato`: Tidspunktet for commit.

## Oppsett av virtuelt miljø

Et virtuelt miljø (`venv`) brukes for å holde prosjektets Python-avhengigheter adskilt fra andre Python-prosjekter.

### Windows

Åpne PowerShell i prosjektmappen:

```powershell
py -m venv .venv
```

Aktiver miljøet:

```powershell
.venv\Scripts\Activate.ps1
```

Hvis aktivering blokkeres av PowerShell, kan man eventuelt bruke:

```powershell
.venv\Scripts\activate.bat
```

Kontroller Python-versjonen:

```powershell
python --version
```

### Mac/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Avhengighetsinstallasjon

Installer nødvendige biblioteker med:

```bash
pip install -r requirements.txt
```

Kontroller installerte pakker:

```bash
pip list
```

Kontroller at keyring er tilgjengelig:

```bash
python -c "import keyring; print('Keyring fungerer')"
```

## Kjøre programmet

Kontroller først at det virtuelle miljøet er aktivert.

Start programmet:

```powershell
py main.py
```

Eksempel på meny:

```text
===== PetersenDC Status =====

1. Vær for et sted
2. Siste commits
0. Avslutt

Velg:
```

Brukeren velger ønsket funksjon ved å skrive inn et tall.

- Valg 1: Skriver inn et stedsnavn og får værinformasjon.
- Valg 2: Henter de siste commit-ene fra GitHub.
- Valg 0: Avslutter programmet.

Programmet bruker feilhåndtering for å vise feilmeldinger dersom API-forespørsler feiler.

## Styrker, begrensninger og videre arbeid

### Styrker

- Gjenbruk av kode gjennom arv fra `ApiBase`.
- Strukturert databehandling med dataclasses.
- Separasjon mellom API-logikk og hovedprogram.
- Sikker håndtering av GitHub-token med keyring.
- Flere forskjellige API-er integrert i samme program.
- Feilhåndtering med `try` og `except`.

### Begrensninger

- Programmet er foreløpig terminalbasert.
- Kartverket bruker første søkeresultat.
- Programmet er avhengig av at eksterne API-er er tilgjengelige.
- Det er behov for mer omfattende testing av ugyldige svar og nettverksfeil.

### Videre utvikling

Mulige forbedringer:

- Legge til strømpris fra Hvakosterstrommen.
- Lage et grafisk brukergrensesnitt.
- Legge til flere geografiske søkemuligheter.
- Presentere værdata og strømpriser i tabeller.
- Legge til logging og mer detaljert feilhåndtering.
- Implementere automatiserte tester.
- Utvide programmet med flere API-integrasjoner.

## Bruk av KI

Jeg har brukt KI som et hjelpemiddel under utviklingen av prosjektet.

Grok Bot (NEMI) ble brukt som veileder for forklaringer, feilsøking av innrykk og mindre rettelser i egen kode.

VS Code Copilot foreslo enkelte kodelinjer. Disse ble gjennomgått og vurdert før bruk.

Teksten under «Endringer» ble formulert med hjelp fra NEMI.

Fikk også hjelp med strukrur og komme igang hvordan jeg skriver denne ReadMe filen^^


### Prompter brukt under utviklingen

1. «da er jeg på pcen Nemi det som er viktig nå er at du hjelper meg å levere oppgaven arbeidskrav 1 og 2 sammen nå»
2. «bare gi meg hele koden jeg skal lime inn vi går gjennom 13 des da skal de fremføres»
3. «kan du vær så snill og fylle det ut for meg så jeg kan levere det nå»

KI har fungert som et støtteverktøy. Målet har vært å forstå hvordan koden fungerer og kunne forklare løsningene selv under fremføringen