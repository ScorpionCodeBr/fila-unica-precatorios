"""Merkle tree over an ordered list of leaves (SHA-256, pure stdlib).

DEMONSTRATION code. The tree commits to the *order* of the leaves:
changing, inserting, removing or reordering any leaf changes the root.
"""
from __future__ import annotations

import hashlib


def _h(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def leaf_hash(payload: bytes) -> bytes:
    # Domain separation: leaves and internal nodes hash differently.
    return _h(b"\x00" + payload)


def _node(left: bytes, right: bytes) -> bytes:
    return _h(b"\x01" + left + right)


def merkle_root(leaves: list[bytes]) -> bytes:
    """Root of the tree over leaf *payloads* (not pre-hashed)."""
    if not leaves:
        return _h(b"empty")
    level = [leaf_hash(p) for p in leaves]
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i + 1] if i + 1 < len(level) else level[i]
            nxt.append(_node(left, right))
        level = nxt
    return level[0]


def inclusion_proof(leaves: list[bytes], index: int) -> list[tuple[bytes, str]]:
    """Return [(sibling_hash, side)] proving leaves[index] is in the tree."""
    if not 0 <= index < len(leaves):
        raise IndexError(index)
    level = [leaf_hash(p) for p in leaves]
    proof: list[tuple[bytes, str]] = []
    idx = index
    while len(level) > 1:
        if idx % 2 == 0:
            sibling = level[idx + 1] if idx + 1 < len(level) else level[idx]
            proof.append((sibling, "R"))
        else:
            proof.append((level[idx - 1], "L"))
        nxt = []
        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i + 1] if i + 1 < len(level) else level[i]
            nxt.append(_node(left, right))
        level = nxt
        idx //= 2
    return proof


def verify_inclusion(payload: bytes, index: int, proof: list[tuple[bytes, str]],
                     root: bytes) -> bool:
    cur = leaf_hash(payload)
    idx = index
    for sibling, side in proof:
        if side == "R":
            cur = _node(cur, sibling)
        else:
            cur = _node(sibling, cur)
        idx //= 2
    return cur == root
