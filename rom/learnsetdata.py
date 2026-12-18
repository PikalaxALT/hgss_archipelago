# rom/learnsetdata.py
#
# Copyright (C) 2026-2027 Scott Norton <pikalaxalt@gmail.com>
# Licensed under MIT. See LICENSE

from collections.abc import Mapping, Sequence
from struct import pack, iter_unpack
from typing import Tuple, Any
from ..data.moves import moves

from ..apnds.narc import Narc


def patch_learnsets(
    wotbl: bytes, patch_data: Mapping[str, Sequence[Tuple[str, Any]]]
) -> bytes:
    narc = Narc.from_bytes(wotbl)
    for id_str, patches in patch_data.items():
        id = int(id_str)
        new_movelearns = [short for short, in iter_unpack("<H", narc.files[id])]
        if new_movelearns[-1] == 0:
            new_movelearns.pop()
        if new_movelearns[-1] == 0xFFFF:
            new_movelearns.pop()
        for key, data in patches:
            match key:
                case "clear_movelearns":
                    new_movelearns.clear()
                case "add_movelearn":
                    new_movelearns.append(moves[data["move"]].id | (data["level"] << 9))
                case "set_move":
                    new_movelearns[data["index"]] &= ~0x1FF
                    new_movelearns[data["index"]] |= moves[data["move"]].id
                case "set_level":
                    new_movelearns[data["index"]] &= ~0xFE00
                    new_movelearns[data["index"]] |= data["level"] << 9
                case "insert_movelearn":
                    new_movelearns.insert(
                        data["index"], moves[data["move"]].id | (data["level"] << 9)
                    )
        new_movelearns.append(0xFFFF)
        if len(new_movelearns) % 2:
            new_movelearns.append(0)
        narc.files[id] = b"".join(pack("<H", movelearn) for movelearn in new_movelearns)
    return narc.to_bytes()
