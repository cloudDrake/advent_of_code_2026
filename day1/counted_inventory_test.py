import pytest
from pathlib import Path
from counted_inventory import CountedInventory

def test_provided_input():
    ids = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    result = CountedInventory(ids).count_top_three_ids_multiplied()
    assert result == 186276


def test_duplicate_ids_are_used_once():
    ids = [1, 2, 2, 3]
    result = CountedInventory(ids).count_top_three_ids_multiplied()
    assert result == 6

def test_uses_all_unique_ids_when_fewer_than_three():
    ids = [4, 2, 4]
    result = CountedInventory(ids).count_top_three_ids_multiplied()
    assert result == 8


def test_rejects_non_integer_ids():
    with pytest.raises(ValueError, match="All IDs must be integers"):
        CountedInventory([1, 2.5]).count_top_three_ids_multiplied()

def test_with_large_input():
    with open(Path(__file__).parent / "test_data_1.txt", "r") as file:
          numbers = [int(line.strip()) for line in file]
    inventory = CountedInventory(numbers)
    assert inventory.count_least_three_ids_multiplied() == 226130328

