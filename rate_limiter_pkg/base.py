from typing import Protocol


class RateLimiter(Protocol):

    def is_req_allowed(self) -> bool: ...
