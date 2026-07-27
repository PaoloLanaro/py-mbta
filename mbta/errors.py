class MBTAError(Exception):
    pass


# Raised for any non-200 response, carrying the parsed JSON-API errors array
class MBTAHTTPError(MBTAError):
    def __init__(self, status_code, errors=None):
        self.status_code = status_code
        self.errors = errors or []
        super().__init__(self._message())

    def _message(self):
        parts = []
        for error in self.errors:
            detail = error.get("detail") or error.get("title") or error.get("code")
            if detail:
                parts.append(detail)
        return f"{self.status_code}: {'; '.join(parts)}" if parts else str(self.status_code)


class MBTABadRequestError(MBTAHTTPError):
    pass


# 403, which the API returns for a missing or invalid api key
class MBTAForbiddenError(MBTAHTTPError):
    pass


class MBTANotFoundError(MBTAHTTPError):
    pass


# 429, keyless requests get 20/min and keyed ones get 1000/min by default
class MBTARateLimitError(MBTAHTTPError):
    def __init__(self, status_code, errors=None, reset_at=None):
        self.reset_at = reset_at
        super().__init__(status_code, errors)


class MBTAServerError(MBTAHTTPError):
    pass


# Raised when a response body cannot be mapped onto a model, usually spec drift
class MBTADecodeError(MBTAError):
    def __init__(self, path, message):
        self.path = path
        super().__init__(f"{path}: {message}")


_BY_STATUS = {
    400: MBTABadRequestError,
    403: MBTAForbiddenError,
    404: MBTANotFoundError,
    429: MBTARateLimitError,
}


def error_for_status(status_code, errors=None, reset_at=None):
    if status_code == 429:
        return MBTARateLimitError(status_code, errors, reset_at)
    if status_code >= 500:
        return MBTAServerError(status_code, errors)
    return _BY_STATUS.get(status_code, MBTAHTTPError)(status_code, errors)
