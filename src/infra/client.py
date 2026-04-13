import httpx

class ClientAPI:
    def __init__(self, base_url: str, token: str):
        self.client = httpx.AsyncClient(
            base_url=base_url,
            headers={"Authorization": f"Bearer {token}"}
        )

    async def request(self, method: str, endpoint: str, **kwargs):
        response = await self.client.request(method, endpoint, **kwargs)
        response.raise_for_status()
        return response.json()