from dataclasses import dataclass
import keyring

from api_base import ApiBase


@dataclass
class Commit:
    sha: str
    melding: str
    dato: str


class GithubApi(ApiBase):
    def getresults(self) -> list[Commit]:
        data = self.getrequest()
        results = []
        for c in data:
            commit = Commit(
                sha=c["sha"][:7],
                melding=c["commit"]["message"],
                dato=c["commit"]["author"]["date"],
            )
            results.append(commit)
        return results


if __name__ == "__main__":
    token = keyring.get_password("petersendc-status", "github")
    gh = GithubApi("https://api.github.com/repos/Snakkaz/petersendc-status/commits",
                   params={"per_page": 5},
                   headers={"Authorization": f"Bearer {token}"})
    for c in gh.getresults():
        print(c)