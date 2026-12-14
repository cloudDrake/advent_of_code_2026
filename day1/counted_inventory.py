import math


class CountedInventory:
    # Public API
    def __init__(self, ids: list[int]) -> None:
        self.ids = ids

    def count_top_three_ids_multiplied(self) -> int:
        # The final entries have the highest occurrence counts.
        return math.prod(self._get_ids_sorted()[-3:])

    def count_least_three_ids_multiplied(self) -> int:
        # The first entries have the lowest occurrence counts.
        return math.prod(self._get_ids_sorted()[:3])

    # Private helpers
    def _get_ids_sorted(self) -> list[int]:
        id_count: dict[int, int] = {}

        # Count the occurrences of each ID, ensuring all are integers.
        for inventory_id in self.ids:
            if not isinstance(inventory_id, int):
                raise ValueError(f"All IDs must be integers. Found: {inventory_id}")
            id_count[inventory_id] = id_count.get(inventory_id, 0) + 1

        # Sort by occurrence count, then by ID value for consistent ordering in case of ties.
        return [
            inventory_id
            for inventory_id, _ in sorted(id_count.items(), key=lambda item: (item[1], item[0]))
        ]
