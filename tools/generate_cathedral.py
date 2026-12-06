#!/usr/bin/env python3
"""Generates the Cathedral of St. Gouda structure template (17 x 40 x 32) as a Minecraft structure .nbt file.

Usage: python3 tools/generate_cathedral.py src/main/resources/data/cheesedimension/structure/cathedral.nbt [--preview]

A tall church built from the three kinds of cheese: cheese block walls, a cheddar plinth, buttresses,
cornices, roof and spire, and moldy cheese in the foundation. Everything inside and the decoration
come from normal blocks: stained glass lancet windows and a rose window, dark oak pews, a quartz altar
with candles, a cross made of dark oak logs, a lectern, chandeliers, a red carpet and a bell in the
tower. The Church Mouse (the priest) stands on the platform in front of the altar.

Axes: x = east, z = south, y = up. The altar is at the north end (z small), the tower with the door at
the south end. The nave walls are x 2 and 14, z 2 and 24 (interior x 3-13, z 3-23); the tower is
x 5-11, z 24-30 (interior x 6-10, z 25-29); the doorstep is z 31-32. The structure is rotated
randomly when it is generated in the world.

Positions the template does not set keep the existing terrain (they are left out of the file).
The script checks that the door and the way from the door to the altar are free.
"""
import sys

import nbt

SX, SY, SZ = 17, 40, 33
CX = 8                       # the middle of the building
WALL_X0, WALL_X1 = 2, 14     # nave side walls
WALL_Z0, WALL_Z1 = 2, 24     # apse (back) wall and the front wall shared with the tower
WALL_TOP = 10                # last row of the nave walls
ROOF_STEPS = 6               # roof rows y 11-16, ridge at y 16
TOWER_X0, TOWER_X1 = 5, 11
TOWER_Z0, TOWER_Z1 = 24, 30
TOWER_TOP = 22               # last row of the tower walls
BELFRY_FLOOR = 16
DOOR_Z = TOWER_Z1
PLATFORM_Z0, PLATFORM_Z1 = 3, 7
ALTAR_Z = 4
PRIEST = ("cheesedimension:church_mouse", CX + 0.5, 2.0, 6.5)

CHEESE = "cheesedimension:cheese_block"
CHEDDAR = "cheesedimension:cheddar_block"
MOLDY = "cheesedimension:moldy_cheese_block"

palette = []
palette_index = {}
grid = {}


def state(name, **props):
    key = (name, tuple(sorted(props.items())))
    if key not in palette_index:
        palette_index[key] = len(palette)
        palette.append((name, {k: str(v).lower() for k, v in props.items()}))
    return palette_index[key]


def put(x, y, z, name, **props):
    assert 0 <= x < SX and 0 <= y < SY and 0 <= z < SZ, (x, y, z)
    grid[(x, y, z)] = state(name if ":" in name else "minecraft:" + name, **props)


def fill(x0, y0, z0, x1, y1, z1, name, **props):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                put(x, y, z, name, **props)


def pane(color, ns):
    """Stained glass pane connected along z ('z') or x ('x')."""
    along_z = ns == "z"
    return dict(name=f"{color}_stained_glass_pane", north=along_z, south=along_z,
                east=not along_z, west=not along_z, waterlogged=False)


def build():
    nave()
    roof()
    apse()
    windows()
    nave_furniture()
    tower()
    check_access()


def nave():
    # Foundation (moldy), checkered floor, plinth, walls and the air inside.
    for x in range(WALL_X0 - 1, WALL_X1 + 2):
        for z in range(WALL_Z0 - 1, WALL_Z1 + 1):
            outer = x in (WALL_X0 - 1, WALL_X1 + 1) or z == WALL_Z0 - 1
            inner = WALL_X0 <= x <= WALL_X1 and WALL_Z0 <= z <= WALL_Z1
            if outer:
                put(x, 0, z, MOLDY)
            elif inner:
                wall = x in (WALL_X0, WALL_X1) or z in (WALL_Z0, WALL_Z1)
                put(x, 0, z, MOLDY if wall else (CHEESE if (x + z) % 2 == 0 else CHEDDAR))
    for x in range(WALL_X0, WALL_X1 + 1):
        for z in range(WALL_Z0, WALL_Z1 + 1):
            wall = x in (WALL_X0, WALL_X1) or z in (WALL_Z0, WALL_Z1)
            for y in range(1, WALL_TOP + 1):
                if wall:
                    put(x, y, z, CHEDDAR if y <= 2 or y == WALL_TOP else CHEESE)
                else:
                    put(x, y, z, "air")
    # Buttresses on the outside, between the windows, with a pinnacle on top.
    for z in (3, 7, 11, 15, 19, 23):
        for x, step in ((WALL_X0 - 1, -1), (WALL_X1 + 1, 1)):
            for y in range(1, WALL_TOP):
                put(x, y, z, CHEDDAR)
            put(x, WALL_TOP, z, CHEESE)
    # Corner quoins in cheddar.
    for x in (WALL_X0, WALL_X1):
        for z in (WALL_Z0,):
            for y in range(1, WALL_TOP + 1):
                put(x, y, z, CHEDDAR)
    # Opening between the nave and the tower: a stepped arch.
    for x in (CX - 1, CX, CX + 1):
        for y in range(1, 5):
            put(x, y, WALL_Z1, "air")
    put(CX, 5, WALL_Z1, "air")


def roof_span(k):
    return WALL_X0 + k, WALL_X1 - k


def roof():
    """Steep stepped gable roof of cheddar, two blocks thick per step, with the gable ends filled in."""
    for k in range(ROOF_STEPS):
        y = WALL_TOP + 1 + k
        lo, hi = roof_span(k)
        for z in range(WALL_Z0, WALL_Z1 + 1):
            for x in range(lo, hi + 1):
                if x <= lo + 1 or x >= hi - 1:
                    put(x, y, z, CHEDDAR)
                elif k == ROOF_STEPS - 1:
                    put(x, y, z, CHEDDAR)
                else:
                    put(x, y, z, "air")
        for z in (WALL_Z0, WALL_Z1):            # gable ends
            for x in range(lo, hi + 1):
                put(x, y, z, CHEESE if x not in (lo, hi) else CHEDDAR)
    # A cheddar cross on top of the back gable.
    for y in (WALL_TOP + ROOF_STEPS + 1, WALL_TOP + ROOF_STEPS + 2):
        put(CX, y, WALL_Z0, CHEDDAR)
    put(CX - 1, WALL_TOP + ROOF_STEPS + 2, WALL_Z0, CHEDDAR)
    put(CX + 1, WALL_TOP + ROOF_STEPS + 2, WALL_Z0, CHEDDAR)
    put(CX, WALL_TOP + ROOF_STEPS + 3, WALL_Z0, CHEDDAR)


def apse():
    """Raised platform, altar with candles, the cross on the back wall, a lectern and the rose window."""
    for x in range(WALL_X0 + 1, WALL_X1):
        for z in range(PLATFORM_Z0, PLATFORM_Z1 + 1):
            put(x, 1, z, CHEESE if (x + z) % 2 else CHEDDAR)
    # Carpet on the platform and the aisle (it ends at the door).
    for z in range(PLATFORM_Z1 + 1, WALL_Z1):
        put(CX, 1, z, "red_carpet")
    for z in range(5, PLATFORM_Z1 + 1):
        put(CX, 2, z, "red_carpet")
    # Altar: quartz table with a white cloth edge, candles and a book.
    for x in (CX - 1, CX, CX + 1):
        put(x, 2, ALTAR_Z, "quartz_block")
        put(x, 3, ALTAR_Z, "white_carpet")
    put(CX - 1, 4, ALTAR_Z, "candle", candles=3, lit=True, waterlogged=False)
    put(CX + 1, 4, ALTAR_Z, "candle", candles=3, lit=True, waterlogged=False)
    put(CX, 4, ALTAR_Z, "chiseled_bookshelf", facing="south",
        slot_0_occupied=True, slot_1_occupied=True, slot_2_occupied=True,
        slot_3_occupied=False, slot_4_occupied=False, slot_5_occupied=False)
    # Lectern to the east of the altar.
    put(CX + 3, 2, 5, "lectern", facing="west", has_book=True, powered=False)
    # Cross on the back wall: stripped dark oak logs, with a candle on each side.
    for y in range(5, 11):
        put(CX, y, WALL_Z0 + 1, "stripped_dark_oak_log", axis="y")
    for x in (CX - 2, CX - 1, CX + 1, CX + 2):
        put(x, 8, WALL_Z0 + 1, "stripped_dark_oak_log", axis="x")
    # Rose window above the cross: stained glass in rings, set in the back gable.
    ring_colors = {0: "yellow", 1: "red", 2: "blue"}
    cy = WALL_TOP + 3
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            d = dx * dx + dy * dy
            if d <= 5:
                put(CX + dx, cy + dy, WALL_Z0, f"{ring_colors[0 if d == 0 else 1 if d <= 2 else 2]}_stained_glass")


def windows():
    # Tall lancet windows (1 wide, 5 high, pointed top) in both nave walls, between the buttresses.
    colors = ["red", "blue", "yellow", "lime", "purple", "orange", "magenta"]
    for i, z in enumerate((5, 9, 13, 17, 21)):
        for x in (WALL_X0, WALL_X1):
            c = colors[(i + (0 if x == WALL_X0 else 3)) % len(colors)]
            for y in range(3, 8):
                put(x, y, z, **pane(c, "z"))
            put(x, 8, z, **pane("white", "z"))
    # Tall slits on both sides of the cross.
    for x in (CX - 4, CX + 4):
        for y in range(4, 9):
            put(x, y, WALL_Z0, **pane("blue" if x < CX else "red", "x"))


def nave_furniture():
    # Pews (dark oak stairs; the backrest is on the door side, so the seats face the altar; a stair's facing is the side of its backrest) on both sides of the aisle.
    for z in range(11, 22, 2):
        for x in (4, 5, 6, 10, 11, 12):
            put(x, 1, z, "dark_oak_stairs", facing="south", half="bottom", shape="straight", waterlogged=False)
    # Chandeliers hang from the ridge: chain and a lantern.
    ridge_y = WALL_TOP + ROOF_STEPS
    for z in (8, 14, 20):
        for y in range(ridge_y - 3, ridge_y):
            put(CX, y, z, "chain", axis="y", waterlogged=False)
        put(CX, ridge_y - 4, z, "lantern", hanging=True, waterlogged=False)
    # Candles in the corners and on the platform edges.
    for x, z in ((3, 3), (13, 3), (3, 8), (13, 8)):
        put(x, 1 + (1 if z <= PLATFORM_Z1 else 0), z, "candle", candles=2, lit=True, waterlogged=False)
    for x, z in ((3, 22), (13, 22)):
        put(x, 1, z, "lantern", hanging=False, waterlogged=False)


def tower():
    ix0, ix1, iz0, iz1 = TOWER_X0 + 1, TOWER_X1 - 1, TOWER_Z0 + 1, TOWER_Z1 - 1
    cz = (TOWER_Z0 + TOWER_Z1) // 2
    for x in range(TOWER_X0 - 1, TOWER_X1 + 2):
        for z in range(TOWER_Z0 + 1, TOWER_Z1 + 2):
            if x in (TOWER_X0 - 1, TOWER_X1 + 1) or z == TOWER_Z1 + 1:
                put(x, 0, z, MOLDY)
    for x in range(TOWER_X0, TOWER_X1 + 1):
        for z in range(TOWER_Z0 + 1, TOWER_Z1 + 1):
            wall = x in (TOWER_X0, TOWER_X1) or z == TOWER_Z1
            corner = x in (TOWER_X0, TOWER_X1) and z == TOWER_Z1
            put(x, 0, z, MOLDY if wall else (CHEESE if (x + z) % 2 == 0 else CHEDDAR))
            for y in range(1, TOWER_TOP + 1):
                if wall:
                    put(x, y, z, CHEDDAR if corner or y <= 3 else CHEESE)
                else:
                    put(x, y, z, "air")
    # Back wall of the tower: the nave front wall, which the nave only builds up to its gable. The
    # arch into the nave (x 7-9 up to y 4, x 8 at y 5) stays open.
    for x in range(TOWER_X0, TOWER_X1 + 1):
        for y in range(1, TOWER_TOP + 1):
            arch = abs(x - CX) <= 1 and y <= 4 or x == CX and y == 5
            if not arch:
                put(x, y, TOWER_Z0, CHEDDAR if x in (TOWER_X0, TOWER_X1) or y <= 3 else CHEESE)
    # Door in the front wall, with a lancet window above and a cheddar frame.
    door = dict(facing="north", hinge="left", open=False, powered=False)
    put(CX, 1, DOOR_Z, "dark_oak_door", half="lower", **door)
    put(CX, 2, DOOR_Z, "dark_oak_door", half="upper", **door)
    for y in range(4, 8):
        put(CX, y, DOOR_Z, **pane("yellow" if y < 7 else "orange", "x"))
    for y in range(1, 4):
        for x in (CX - 1, CX + 1):
            put(x, y, DOOR_Z, CHEDDAR)
    put(CX, 3, DOOR_Z, CHEDDAR)
    # Lancet windows high in the other tower walls.
    for y in range(9, 14):
        put(TOWER_X0, y, cz, **pane("blue", "z"))
        put(TOWER_X1, y, cz, **pane("red", "z"))
    # Doorstep: two rows of steps in front of the door, with free air above.
    for x in (CX - 1, CX, CX + 1):
        for z in (DOOR_Z + 1, DOOR_Z + 2):
            put(x, 0, z, CHEDDAR)
            for y in range(1, 5):
                put(x, y, z, "air")
    for z in (DOOR_Z + 1, DOOR_Z + 2):
        for x in (CX - 2, CX + 2):
            put(x, 0, z, MOLDY)
    # Torches beside the door, outside.
    for x in (CX - 1, CX + 1):
        put(x, 4, DOOR_Z + 1, "wall_torch", facing="south")
    # Belfry: floor, open arches on four sides, a bell hanging from the ceiling.
    for x in range(ix0, ix1 + 1):
        for z in range(iz0, iz1 + 1):
            put(x, BELFRY_FLOOR, z, "dark_oak_planks")
            put(x, TOWER_TOP, z, "dark_oak_planks")
    top = TOWER_TOP - 1
    for y in range(BELFRY_FLOOR + 1, top + 1):
        put(CX, y, DOOR_Z, "air")
        put(TOWER_X0, y, cz, "air")
        put(TOWER_X1, y, cz, "air")
    put(CX, top, cz, "bell", attachment="ceiling", facing="north", powered=False)
    # Cornice and spire.
    for x in range(TOWER_X0, TOWER_X1 + 1):
        for z in range(TOWER_Z0, TOWER_Z1 + 1):
            if x in (TOWER_X0, TOWER_X1) or z in (TOWER_Z0, TOWER_Z1):
                put(x, TOWER_TOP + 1, z, CHEDDAR)
            else:
                put(x, TOWER_TOP + 1, z, CHEESE)
    y = TOWER_TOP + 2
    for half, height in ((3, 2), (2, 3), (1, 5), (0, 3)):
        for _ in range(height):
            for x in range(CX - half, CX + half + 1):
                for z in range(cz - half, cz + half + 1):
                    put(x, y, z, CHEDDAR if half else CHEESE)
            y += 1
    # Cross of gold at the very top.
    put(CX, y, cz, "gold_block")
    put(CX, y + 1, cz, "gold_block")
    put(CX - 1, y + 1, cz, "gold_block")
    put(CX + 1, y + 1, cz, "gold_block")
    put(CX, y + 2, cz, "gold_block")
    assert y + 2 < SY, y


def block_at(x, y, z):
    s = grid.get((x, y, z))
    return None if s is None else palette[s][0]


def check_access():
    """Fails if anything blocks the way from the doorstep through the tower and the aisle to the platform."""
    assert block_at(CX, 1, DOOR_Z) == "minecraft:dark_oak_door" and block_at(CX, 2, DOOR_Z) == "minecraft:dark_oak_door"
    assert block_at(CX, 0, DOOR_Z + 1) == CHEDDAR and block_at(CX, 0, DOOR_Z + 2) == CHEDDAR
    for z in range(DOOR_Z + 2, PLATFORM_Z1, -1):
        if z == DOOR_Z:
            continue
        for y, passable in ((1, ("minecraft:air", "minecraft:red_carpet")), (2, ("minecraft:air",)),
                            (3, ("minecraft:air",))):
            assert block_at(CX, y, z) in passable, f"blocked at {(CX, y, z)}: {block_at(CX, y, z)}"


def write_nbt(path):
    blocks = []
    for (x, y, z), s in sorted(grid.items()):
        blocks.append({"pos": ("list", ("int", [x, y, z])), "state": ("int", s)})
    name, px, py, pz = PRIEST
    priest = {
        "pos": ("list", ("double", [px, py, pz])),
        "blockPos": ("list", ("int", [int(px), int(py), int(pz)])),
        "nbt": ("compound", {"id": ("string", name), "PersistenceRequired": ("byte", 1)}),
    }
    root = {
        "DataVersion": ("int", nbt.DATA_VERSION),
        "size": ("list", ("int", [SX, SY, SZ])),
        "palette": ("list", ("compound", [nbt.palette_entry(n, p) for n, p in palette])),
        "blocks": ("list", ("compound", blocks)),
        "entities": ("list", ("compound", [priest])),
    }
    nbt.write_gzipped(path, root)


SYMBOLS = {"cheese_block": "#", "cheddar_block": "D", "moldy_cheese_block": "M", "air": ".",
           "red_carpet": "_", "white_carpet": "w", "quartz_block": "Q", "candle": "i", "lantern": "l",
           "dark_oak_stairs": "s", "dark_oak_door": "d", "dark_oak_planks": "p", "chain": "|",
           "stripped_dark_oak_log": "+", "gold_block": "G", "bell": "B", "lectern": "L",
           "wall_torch": "t", "chiseled_bookshelf": "b"}


def symbol(x, y, z):
    b = block_at(x, y, z)
    if b is None:
        return " "
    n = b.split(":")[1]
    if n.endswith("stained_glass_pane") or n.endswith("stained_glass"):
        return "g"
    return SYMBOLS[n]


def preview():
    for y in (0, 1, 2, 4, 9, 12, 17, 21, 25):
        print(f"--- layer y={y} (north at top) ---")
        for z in range(SZ):
            print("".join(symbol(x, y, z) for x in range(SX)))
    print("--- cross-section x=8 through the door (north at left, up at top) ---")
    for y in reversed(range(SY)):
        print("".join(symbol(CX, y, z) for z in range(SZ)))


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        preview()
    write_nbt(sys.argv[1])
    solid = sum(1 for s in grid.values() if palette[s][0] != "minecraft:air")
    print("wrote", sys.argv[1], "with", solid, "blocks and", len(palette), "block states")
