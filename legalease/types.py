from dataclasses import dataclass
@dataclass(frozen=True)
class Source:
    location: str
    text: str
    method: str
@dataclass(frozen=True)
class Clause:
    id: str
    location: str
    heading: str
    text: str
    method: str
@dataclass(frozen=True)
class Document:
    name: str
    digest: str
    sources: tuple[Source, ...]
    warnings: tuple[str, ...]
