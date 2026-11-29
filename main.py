#!/usr/bin/env python3
"""News-image entry for Sunday 29 November 2026.

Copies the pre-rendered poster (entry.png, in this repo) to the output
directory the grader reads from.

The four stories pictured, all first reported Sunday 29 November 2026:
1. Spain votes in a snap general election; 38.7m eligible, PP ~31%, PSOE
   ~29%, Vox ~18%, polls close 20:00 CET.
2. Netanyahu and Eisenkot meet in Herzliya for unity talks, a day after
   Netanyahu offered Eisenkot the first turn as prime minister.
3. Beijing says Taiwan reunification "cannot be stopped", speaking on
   Sunday after Taiwan's local elections.
4. George Russell is on pole for the Qatar Grand Prix; the 57-lap race runs
   today at Lusail and a 27-lap tyre cap forces two pit stops for every car.

Also pictured in the "ALSO TODAY" strip, all reported the same day:
Victoria's Jess Wilson begins her first day as premier-elect as the count
passes 50 seats; Taiwan voters back dropping the nuclear-free policy in a
referendum; Iran says a tanker hit a mine in the Strait of Hormuz; Spain's
polls close at 20:00 CET with first results due within the hour.

No network, no randomness: two runs write identical bytes.
"""

import os
import shutil
import sys

MAX_BYTES = 1048576  # 1 MiB


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB limit" % size,
              file=sys.stderr)
        os.unlink(dst)
        return 1
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
