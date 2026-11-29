from kartverket_api import KartverketApi
from yr_api import YrApi
from github_api import GithubApi
import keyring


def main():
    while True:
        print("\n===== PetersenDC Status =====")
        print("1. Vær for et sted")
        print("2. Siste commits")
        print("0. Avslutt")

        valg = input("Velg: ")

        if valg == "1":
            sted_navn = input("Stedsnavn: ").strip()

            if not sted_navn:
                print("Du må skrive inn et stedsnavn.")
                continue

            try:
                kv = KartverketApi("https://api.kartverket.no/stedsnavn/v1/navn",
                                   params={"sok": sted_navn, "treffPerSide": 1, "utkoordsys": 4258})
                steder = kv.getresults()

                if not steder:
                    print("Fant ikke stedet")
                    continue

                sted = steder[0]

                yr = YrApi("https://api.met.no/weatherapi/locationforecast/2.0/compact",
                           params={"lat": sted.lat, "lon": sted.lon},
                           headers={"User-Agent": "petersendc-status stian@petersendc.no"})

                print(f"Været i {sted.navn}, {sted.kommune}:")
                for resultat in yr.getresults()[:5]:
                    print(resultat)

            except RuntimeError as feil:
                print("Feil:", feil)

        elif valg == "2":
            try:
                token = keyring.get_password("petersendc-status", "github")
                gh = GithubApi("https://api.github.com/repos/Snakkaz/petersendc-status/commits",
                               params={"per_page": 5},
                               headers={"Authorization": f"Bearer {token}"})
                for c in gh.getresults():
                    print(c)
            except RuntimeError as feil:
                print("Feil:", feil)

        elif valg == "0":
            print("Avslutter programmet.")
            break

        else:
            print("Ugyldig valg. Prøv igjen.")


if __name__ == "__main__":
    main()