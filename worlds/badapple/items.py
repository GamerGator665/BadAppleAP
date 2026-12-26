from typing import NamedTuple, Optional

from BaseClasses import Item, ItemClassification


class BadItem(Item):
    game = "Bad Apple"


class BadItemData(NamedTuple):
    code: Optional[int] = None
    type: ItemClassification = ItemClassification.filler


item_data: dict[str, BadItemData] = {
    "Colour Depth":                                    BadItemData(1),
    "Frame Unlock":                                    BadItemData(2, ItemClassification.progression),
    "Second Unlock":                                   BadItemData(3, ItemClassification.progression),
    "Video Unlock":                                    BadItemData(4, ItemClassification.progression),
    "Apple":                                           BadItemData(5),
    "V-Sync Frame":                                    BadItemData(6),
    "Set Aspect Ratio to 4:3":                         BadItemData(7),
}