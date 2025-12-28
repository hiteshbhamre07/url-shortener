class UrlStore:
    def __init__(self):
        self._urls = {}
        self._clicks = {}

    def save(self, code, url):
        self._urls[code] = url
        self._clicks[code] = 0

    def get(self, code):
        return self._urls.get(code)

    def exists(self, code):
        return code in self._urls

    def increment(self, code):
        self._clicks[code] += 1

    def clicks(self, code):
        return self._clicks.get(code, 0)
