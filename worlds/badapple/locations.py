from typing import NamedTuple, Optional

from BaseClasses import Location


class BadLocation(Location):
    game = "Bad Apple"


location_table: dict[str, int] = {
    f"Frame {frame}":  frame
    for frame in range(1, 6573)
}
