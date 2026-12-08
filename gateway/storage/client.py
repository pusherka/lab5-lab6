import httpx

from gateway.domain.service import Item, StorageUnavailable


class StorageClient:
    def __init__(self, base_url: str, timeout: float) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method: str, path: str, payload: dict[str, str] | None = None) -> httpx.Response:
        try:
            response = httpx.request(
                method, f"{self.base_url}{path}", timeout=self.timeout, json=payload
            )
            if response.status_code >= 500:
                raise StorageUnavailable("storage returned a server error")
            return response
        except httpx.RequestError as exc:
            raise StorageUnavailable("storage is unreachable") from exc

    def create(self, name: str) -> Item:
        response = self._request("POST", "/items", payload={"name": name})
        if response.status_code != 201:
            raise StorageUnavailable("storage rejected the request")
        data = response.json()
        return Item(id=data["id"], name=data["name"])

    def get(self, item_id: int) -> Item | None:
        response = self._request("GET", f"/items/{item_id}")
        if response.status_code == 404:
            return None
        if response.status_code != 200:
            raise StorageUnavailable("storage rejected the request")
        data = response.json()
        return Item(id=data["id"], name=data["name"])
