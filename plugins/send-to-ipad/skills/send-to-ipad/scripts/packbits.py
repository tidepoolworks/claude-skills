"""Pure-Python PackBits (RLE) encoder, a drop-in for pytoshop's compiled ``packbits`` module.

Adobe Fresco rejects PSDs whose channel data is ZIP-compressed ("format not supported").
Photoshop itself writes RLE, i.e. PackBits. pytoshop can write RLE, but its compiled
``packbits`` extension often fails to build, leaving ``NameError: packbits`` at save time.

Install it before saving with pytoshop::

    import pytoshop.codecs, packbits
    if not hasattr(pytoshop.codecs, "packbits"):
        pytoshop.codecs.packbits = packbits.PackBits

Run this file directly to self-test the encoder against a reference decoder.
"""
import numpy as np


class PackBits:
    @staticmethod
    def encode(row):
        b = np.frombuffer(
            row if isinstance(row, (bytes, bytearray)) else np.ascontiguousarray(row).tobytes(),
            np.uint8,
        )
        n, out = len(b), bytearray()
        if n == 0:
            return bytes(out)

        def literal(seg):
            for i in range(0, len(seg), 128):
                chunk = seg[i:i + 128]
                out.append(len(chunk) - 1)
                out.extend(chunk.tobytes())

        change = np.flatnonzero(b[1:] != b[:-1]) + 1
        starts, ends = np.concatenate(([0], change)), np.concatenate((change, [n]))
        long_runs = ends - starts >= 3
        lit = 0
        for s, e in zip(starts[long_runs], ends[long_runs]):
            literal(b[lit:s])
            run, val = e - s, int(b[s])
            while run >= 2:
                k = min(run, 128)
                out.append(257 - k)  # header -(k-1) as a signed byte: repeat next byte k times
                out.append(val)
                run -= k
            lit = e - run  # a leftover single byte joins the next literal
        literal(b[lit:])
        return bytes(out)


def decode(data):
    """Reference PackBits decoder, used by the self-test."""
    out, i = bytearray(), 0
    while i < len(data):
        h = data[i]
        i += 1
        if h < 128:
            out += data[i:i + h + 1]
            i += h + 1
        elif h > 128:
            out += bytes([data[i]]) * (257 - h)
            i += 1
    return bytes(out)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    cases = [b"", b"a", b"aa", b"aaa", b"ab" * 200, b"\x00" * 1000, bytes(range(256)) * 3]
    cases += [rng.integers(0, 3, rng.integers(1, 2000), dtype=np.uint8).tobytes() for _ in range(500)]
    for c in cases:
        assert decode(PackBits.encode(c)) == c, c[:40]
    print(f"ok: {len(cases)} round-trips")
