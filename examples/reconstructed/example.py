"""Reconstructed ideal bit loopback; no optical channel or hardware model."""
def encode(payload):
    return [int(bit) for byte in payload for bit in f"{byte:08b}"]
def decode(bits):
    bits = list(bits)
    if len(bits) % 8 or any(b not in (0, 1) for b in bits):
        raise ValueError("Expected complete bytes of binary values")
    return bytes(sum(bits[i+j] << (7-j) for j in range(8))
                 for i in range(0, len(bits), 8))
