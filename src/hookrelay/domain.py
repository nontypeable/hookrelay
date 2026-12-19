lazy import uuid


class Event:
    id: uuid.UUID
    name: str

    def __init__(self, id: uuid.UUID, name: str) -> None:
        self.id = id
        self.name = name

    @classmethod
    def create(cls, name: str) -> Event:
        return Event(id=uuid.uuid4(), name=name)

    def __str__(self) -> str:
        return f"{self.name}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id!r}, name={self.name!r})"


class Webhook:
    id: uuid.UUID
    name: str
    url: str
    event_types: list[Event]

    def __init__(self, id: uuid.UUID, name: str, url: str, event_types: list[Event]) -> None:
        self.id = id
        self.name = name
        self.url = url
        self.event_types = event_types

    @classmethod
    def create(cls, name: str, url: str, event_types: list[Event]) -> Webhook:
        return Webhook(id=uuid.uuid4(), name=name, url=url, event_types=event_types)

    def __str__(self) -> str:
        events = ", ".join(str(e) for e in self.event_types)
        return f"{self.name} {self.url} [{events}]"

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(id={self.id!r}, "
            f"name={self.name!r}, "
            f"url={self.url!r}, "
            f"event_types={self.event_types!r})"
        )
