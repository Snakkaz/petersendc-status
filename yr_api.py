from api_base import ApiBase
from dataclasses import dataclass


@dataclass
class Vaer:
    tid: str
    temperatur: float
    vind: float


class YrApi(ApiBase):
    def getresults(self) -> list[Vaer]:
        data = self.getrequest()
        results = []
        for item in data['properties']['timeseries']:
            tid = item['time']
            temperatur = item['data']['instant']['details']['air_temperature']
            vind = item['data']['instant']['details']['wind_speed']
            results.append(Vaer(tid, temperatur, vind))
        return results


if __name__ == "__main__":
    from kartverket_api import KartverketApi
    kv = KartverketApi("https://api.kartverket.no/stedsnavn/v1/navn",
                       params={"sok": "Drammen", "treffPerSide": 1, "utkoordsys": 4258})
    sted = kv.getresults()[0]
    yr = YrApi("https://api.met.no/weatherapi/locationforecast/2.0/compact",
               params={"lat": sted.lat, "lon": sted.lon},
               headers={"User-Agent": "petersendc-status stian@petersendc.no"})
    for v in yr.getresults()[:5]:
        print(v)