from api_base import ApiBase
from dataclasses import dataclass


@dataclass
class Sted:
    navn: str
    kommune: str
    lat: float
    lon: float


class KartverketApi(ApiBase):
    def getresults(self) -> list[Sted]:
        data = self.getrequest()
        steder = []
        for treff in data["navn"]:
            sted = Sted(
                navn=treff["skrivemåte"],
                kommune=treff["kommuner"][0]["kommunenavn"],
                lat=treff["representasjonspunkt"]["nord"],
                lon=treff["representasjonspunkt"]["øst"],
            )
            steder.append(sted)
        return steder


if __name__ == "__main__":
    api = KartverketApi("https://api.kartverket.no/stedsnavn/v1/navn",
                        params={"sok": "Drammen", "treffPerSide": 5, "utkoordsys": 4258})
    for s in api.getresults():
        print(s)