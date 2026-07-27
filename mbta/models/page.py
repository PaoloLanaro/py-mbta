from dataclasses import dataclass, field

from mbta.models.common import Links, ResourceIdentifier


# The list envelope, what swagger calls Alerts/Routes/etc. Iterate it to reach the models
@dataclass
class Page[T]:
    data: list[T]
    links: Links | None = None
    # Keyed by (type, id) so a relationship can be looked up without scanning
    included: dict[tuple[str, str], object] = field(default_factory=dict)

    def __iter__(self):
        return iter(self.data)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        return self.data[index]

    def __bool__(self):
        return bool(self.data)

    # Resolves a relationship into the object `include=` fetched alongside it
    def resolve(self, relationship):
        if relationship is None or relationship.data is None:
            return None
        if isinstance(relationship.data, list):
            return [self._lookup(item) for item in relationship.data]
        return self._lookup(relationship.data)

    def _lookup(self, identifier: ResourceIdentifier):
        return self.included.get((identifier.type, identifier.id))

    @property
    def has_next(self) -> bool:
        return bool(self.links and self.links.get("next"))
