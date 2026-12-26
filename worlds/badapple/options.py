from dataclasses import dataclass

from Options import Choice, DefaultOnToggle, PerGameCommonOptions, StartInventoryPool, Toggle

class frameUnlockMode(Choice):
    """Choose how you unlock frames!
    Frame: Each frame is an unlock. An item to a location, one filler item.
    Second: Each second is an unlock. An item to thirty locations. 6353 filler items.
    Video: The video is an unlock. Just... don't choose this one. An item instantly gives Go-Mode. 6571 filler items. FAILS GENERATION ON IT'S OWN.
    If you are not choosing Per Frame, I reccomend putting 'Colour Depth' in local items. Otherwise, this will ruin the multiworld experience!"""
    display_name = "Frame Unlock Mode"
    option_frame = 0
    option_second = 1
    option_video = 2

@dataclass
class BadOptions(PerGameCommonOptions):
    start_inventory_from_pool: StartInventoryPool
    progressionItems: frameUnlockMode

