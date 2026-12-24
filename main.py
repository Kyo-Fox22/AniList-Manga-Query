import requests

query = """
query ($page: Int $genres: [String]) {
    Page (page: $page) {
        media (genre_in: $genres) {
            id
            title {
                romaji
                english
            }
        }
    }
}
"""

variables = {
    'page': 1,
    'genres': ['romance']
}
url = "https://graphql.anilist.co"

result = requests.post(url, json = {'query': query, 'variables':variables})
print(result.json()['data'])