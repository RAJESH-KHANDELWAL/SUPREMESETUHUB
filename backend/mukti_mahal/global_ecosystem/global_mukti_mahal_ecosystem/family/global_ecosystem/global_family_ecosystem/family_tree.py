"""Genealogy metadata for fictional families."""
from dataclasses import dataclass
from uuid import UUID

@dataclass(frozen=True)
class FamilyTree:
    family_id: UUID
    parent_links: tuple[tuple[UUID, UUID], ...] = ()

    def __post_init__(self):
        if len(set(self.parent_links)) != len(self.parent_links):
            raise ValueError("Duplicate parent links")
        graph = {}
        for parent, child in self.parent_links:
            graph.setdefault(parent, set()).add(child)
        def visit(node, ancestors):
            if node in ancestors:
                raise ValueError("Cyclic ancestry")
            for child in graph.get(node, ()):
                visit(child, ancestors | {node})
        for node in graph:
            visit(node, set())
