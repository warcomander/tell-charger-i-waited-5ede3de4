"""One Percent, One Last Line.

A smartphone at 1 percent battery says its last words. The joke is a
small self-defeat loop: instead of plugging the phone in, its owner is
spending the final charge filming the death in 4K with the flash on,
while the charger that could save it sits in the owner's own pocket.
The closing beat is the phone's quiet verdict to that charger.
"""

import os

# The entry: 94 characters, one dramatic final line in the phone's own
# voice, with the punch saved for the last three words. It stays well
# under the 160-character gate so every word has to earn its place.
LAST_LINE = (
    "1%. You're filming my death in 4K with the flash on. "
    "Tell the charger in your pocket I waited."
)


def main() -> None:
    """Write the phone's last line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LAST_LINE + "\n")


if __name__ == "__main__":
    main()
