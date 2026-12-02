import requests


class OpenDentalClient:

    def __init__(
        self,
        base_url: str,
        api_key: str
    ):
        self.base_url = base_url
        self.api_key = api_key

    @property
    def headers(self):

        return {
            "Authorization": self.api_key
        }

    def get_patients(self):

        url = f"{self.base_url}/patients"

        response = requests.get(
            url,
            headers=self.headers
        )

        response.raise_for_status()

        return response.json()

    def get_claims(self):

        url = f"{self.base_url}/claims"

        response = requests.get(
            url,
            headers=self.headers
        )

        response.raise_for_status()

        return response.json()