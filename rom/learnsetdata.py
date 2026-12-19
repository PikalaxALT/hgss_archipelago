# rom/learnsetdata.py
#
# Copyright (C) 2026-2027 Scott Norton <pikalaxalt@gmail.com>
# Licensed under MIT. See LICENSE

from collections.abc import Mapping, Sequence
from struct import pack
from typing import Tuple, Any
from ..data.moves import moves

from ..apnds.narc import Narc


def patch_learnsets(
    wotbl: bytes, patch_data: Mapping[str, Sequence[Tuple[str, Any]]]
) -> bytes:
    narc = Narc.from_bytes(wotbl)
    for id_str, patches in patch_data.items():
        id = int(id_str)
        new_movelearns = [moves[move].id | (level << 9) for level, move in patches]
        new_movelearns.append(0xFFFF)  # terminator
        if len(new_movelearns) % 2:
            new_movelearns.append(0)
        narc.files[id] = b"".join(pack("<H", movelearn) for movelearn in new_movelearns)
    return narc.to_bytes()
