#!/usr/bin/env python3
"""Publish the bundled news front page.

This script takes the entry.png that ships next to it and places an
exact copy at /output/entry.png. It is deliberately boring: no
network calls, no clock reads, no random numbers. Every run reads
the same input bytes and writes the same output bytes, so running it
twice changes nothing about the result.
"""

import hashlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"
TARGET_DIR = Path("/output")
TARGET = TARGET_DIR / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
EXPECTED_EDGE = 1024
EXPECTED_DIGEST = (
    "45a023b895f00d78b1dac2c3f8663d406e09211eb5b13d476f3362c78dd075a6"
)


def fail(message):
    """Print a problem to stderr and stop with a non-zero exit."""
    print(f"publish failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_bundle():
    """Load the bundled image and reject anything that is not a PNG."""
    if not BUNDLED.is_file():
        fail(f"bundled image missing: {BUNDLED}")
    blob = BUNDLED.read_bytes()
    if len(blob) > MAX_BYTES:
        fail(
            f"bundled image is {len(blob)} bytes, over the "
            f"{MAX_BYTES}-byte limit"
        )
    if not blob.startswith(PNG_SIGNATURE):
        fail("bundled image does not start with the PNG signature")
    return blob


def edge_lengths(blob):
    """Pull width and height out of the IHDR chunk."""
    if len(blob) < 33:
        fail("bundled image is too short to hold an IHDR chunk")
    chunk_length = struct.unpack(">I", blob[8:12])[0]
    if chunk_length != 13:
        fail(
            f"IHDR chunk claims {chunk_length} data bytes, "
            "but a valid IHDR chunk always holds exactly 13"
        )
    if blob[12:16] != b"IHDR":
        fail("first chunk is not IHDR; not a well-formed PNG")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def check_edges(blob):
    """Insist the front page is exactly 1024 by 1024 pixels."""
    width, height = edge_lengths(blob)
    if width != EXPECTED_EDGE or height != EXPECTED_EDGE:
        fail(
            f"image is {width}x{height}, expected "
            f"{EXPECTED_EDGE}x{EXPECTED_EDGE}"
        )


def digest(blob):
    """Return the SHA-256 hex digest of a byte string."""
    return hashlib.sha256(blob).hexdigest()


def publish(blob):
    """Write the exact bytes to /output and prove the copy matches."""
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)
    written = TARGET.read_bytes()
    if written != blob:
        fail("bytes read back from /output differ from the bundled image")
    if digest(written) != EXPECTED_DIGEST:
        fail("SHA-256 of the published copy does not match the bundle")


def main():
    blob = read_bundle()
    check_edges(blob)
    publish(blob)
    print(
        f"published {len(blob)} bytes to {TARGET} "
        f"(sha256 {digest(blob)})"
    )


if __name__ == "__main__":
    main()
