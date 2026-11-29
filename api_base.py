from abc import ABC, abstractmethod
from dataclasses import dataclass
import requests

@dataclass
class Vits:
    oppsett: str
    poeng: str

class ApiBase(ABC):
    def __init__(self, url: str, params=None, headers=None):
        self.url = url
        self.params = params
        self.headers = headers

    def getrequest(self) -> dict:
        try:
            svar = requests.get(self.url, params=self.params, headers=self.headers, timeout=10)
            svar.raise_for_status()
            return svar.json()
        except requests.RequestException as feil:
            raise RuntimeError(f"Klarte ikke hente {self.url}") from feil
        finally:
            print("Forsøk ferdig")

    @abstractmethod
    def getresults(self):
        ...

class VitseApi(ApiBase):
    def getresults(self) -> Vits:
        data = self.getrequest()
        return Vits(oppsett=data["setup"], poeng=data["delivery"])

if __name__ == "__main__":
    api = VitseApi("https://v2.jokeapi.dev/joke/Any?type=twopart&safe-mode")
    vits = api.getresults()
    print(vits.oppsett)
    print(vits.poeng)