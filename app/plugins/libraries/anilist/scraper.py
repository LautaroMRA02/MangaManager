
import requests

from app.plugins.base import MangaSearchResult
from app.plugins.libraries.base import LibraryPlugin


class AniListScraper(LibraryPlugin):

    name = "AniList"
    plugin_id = "anilist"
    version = "1.0.0"
    category = "libraries"
    description = (
        "Catálogo de manga y anime con búsqueda mediante GraphQL."
    )

    BASE_URL = "https://graphql.anilist.co"

    LANGUAGE_BY_COUNTRY = {
        "JP": "ja",
        "KR": "ko",
        "CN": "zh",
        "TW": "zh",
    }

    SEARCH_QUERY = """
    query ($search: String!, $page: Int!, $perPage: Int!) {
        Page(page: $page, perPage: $perPage) {
            media(
                search: $search,
                type: MANGA,
                isAdult: false,
                sort: [SEARCH_MATCH]
            ) {
                id
                title {
                    romaji
                    english
                    native
                }
                synonyms
                countryOfOrigin
                description
                coverImage {
                    large
                    extraLarge
                }
                siteUrl
            }
        }
    }
    """

    def __init__(self):
        super().__init__()

        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "MangaManager/1.0",
        })

    def _add_title(
        self,
        titles,
        language,
        name,
        original=False
    ):
        if not name:
            return

        # Evitar títulos duplicados.
        for item in titles:
            if item["name"].casefold() == name.casefold():
                if original:
                    item["original"] = True
                return

        titles.append({
            "language": language,
            "name": name,
            "original": original,
        })

    def search(self, query: str) -> list[MangaSearchResult]:
        response = self.session.post(
            self.BASE_URL,
            json={
                "query": self.SEARCH_QUERY,
                "variables": {
                    "search": query,
                    "page": 1,
                    "perPage": 10,
                },
            },
            timeout=20,
        )

        response.raise_for_status()

        data = response.json()

        # GraphQL puede devolver errores aunque HTTP sea 200.
        if data.get("errors"):
            messages = [
                error.get("message", "Error desconocido")
                for error in data["errors"]
            ]
            raise RuntimeError(
                "Error de AniList: " + "; ".join(messages)
            )

        media_list = (
            data.get("data", {})
            .get("Page", {})
            .get("media", [])
        )

        results = []

        for media in media_list:
            titles_data = media.get("title") or {}
            country = media.get("countryOfOrigin") or ""

            original_language = self.LANGUAGE_BY_COUNTRY.get(
                country,
                "unknown"
            )

            manga_titles = []

            native = titles_data.get("native")
            romaji = titles_data.get("romaji")
            english = titles_data.get("english")

            # Título original.
            if native:
                self._add_title(
                    manga_titles,
                    original_language,
                    native,
                    original=True,
                )

            # Romanización.
            if romaji:
                self._add_title(
                    manga_titles,
                    "ja-ro" if country == "JP" else "romaji",
                    romaji,
                    original=not native,
                )

            # Título en inglés.
            if english:
                self._add_title(
                    manga_titles,
                    "en",
                    english,
                )

            # Títulos alternativos.
            for synonym in media.get("synonyms") or []:
                self._add_title(
                    manga_titles,
                    "unknown",
                    synonym,
                )

            # Título principal para mostrar en los resultados.
            title = (
                english
                or romaji
                or native
                or "Sin título"
            )

            cover_data = media.get("coverImage") or {}

            cover_url = (
                cover_data.get("extraLarge")
                or cover_data.get("large")
                or ""
            )

            results.append(
                MangaSearchResult(
                    source_id=str(media["id"]),
                    title=title,
                    url=media.get("siteUrl") or "",
                    cover_url=cover_url,
                    description=media.get("description") or "",
                    original_language=original_language,
                    titles=manga_titles,
                )
            )

        return results
