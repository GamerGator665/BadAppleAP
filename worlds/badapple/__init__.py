from typing import Callable
from random import randint
from BaseClasses import CollectionState, Region
from worlds.AutoWorld import World
from worlds.generic.Rules import set_rule

from .items import BadItem, item_data
from .locations import BadLocation, location_table, location_table
from .options import BadOptions
from .components import components


class BadWorld(World):
    """Archipelago has two colours.
    As such, it shall play Bad Apple."""

    game = "Bad Apple"
    options: BadOptions
    options_dataclass = BadOptions
    location_name_to_id = location_table
    item_name_to_id = {name: data.code for name, data in item_data.items()}

    def create_item(self, name: str) -> BadItem:
        return BadItem(name, item_data[name].type, item_data[name].code, self.player)

    def create_items(self) -> None:
        itemPool: list[BadItem] = []
        if self.options.progressionItems == 0:
            self.push_precollected(self.create_item("Frame Unlock"))
            itemPool.append(self.create_item("Colour Depth"))
            for count in range(6571):
                itemPool.append(self.create_item("Frame Unlock"))
        elif self.options.progressionItems == 1:
            self.push_precollected(self.create_item("Second Unlock"))
            for count in range(219):
                itemPool.append(self.create_item("Second Unlock"))
            for count in range(6353):
                random = randint(1 , 4)
                if random == 1:
                    itemPool.append(self.create_item("Colour Depth"))
                elif random == 2:
                    itemPool.append(self.create_item("Apple"))
                elif random == 3:
                    itemPool.append(self.create_item("V-Sync Frame"))
                elif random == 4:
                    itemPool.append(self.create_item("Set Aspect Ratio to 4:3"))
        elif self.options.progressionItems == 2:
            itemPool.append(self.create_item("Video Unlock"))
            for count in range(6571):
                random = randint(1 , 4)
                if random == 1:
                    itemPool.append(self.create_item("Colour Depth"))
                elif random == 2:
                    itemPool.append(self.create_item("Apple"))
                elif random == 3:
                    itemPool.append(self.create_item("V-Sync Frame"))
                elif random == 4:
                    itemPool.append(self.create_item("Set Aspect Ratio to 4:3"))

        self.multiworld.itempool += itemPool

    def create_regions(self) -> None:
        """Used to create regions.
        Archipelago expects every multiworld to contain a region called "Menu".
        At least, that's what I gathered from KeyError: 'Menu'.
        Additionally, there isn't really much need for regions.
        As such, the only region is titled "Menu"."""
        badRegion = Region("Menu", self.player, self.multiworld)
        for frame in range(1, 6573):
            badRegion.add_locations({f"Frame {frame}": frame}, BadLocation)

        self.multiworld.regions.append(badRegion)

    def get_filler_item_name(self) -> str:
        return "Colour Depth"

    def set_rules(self) -> None:
        mode = self.options.progressionItems

        for frame in range(1, 6573):

            if mode == 0:
                item_name = "Frame Unlock"
                required = frame
            elif mode == 1:
                item_name = "Second Unlock"
                required = (frame + 29) // 30
            elif mode == 2:
                item_name = "Video Unlock"
                required = 1
            location = self.multiworld.get_location(
                f"Frame {frame}", self.player
            )
            set_rule(
                location,
                lambda state, item=item_name, count=required:
                    state.has(item, self.player, count)
            )

    def set_completion_condition(self) -> None:
        self.multiworld.completion_condition[self.player] = lambda state: \
            state.checked("Frame 6572", self.player)


    def fill_slot_data(self) -> dict:
        return {
            "world_version":    0.1,
            "frame_unlock_mode":        self.options.progressionItems.value,
            "Bad Apple?":            "Yes.",
        }
