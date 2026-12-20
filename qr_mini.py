"""
Minimal, zero-dependency ISO/IEC 18004 QR Code matrix generator (Versions 1..6, ECC Level L).
Produces a 2D list of 0/1 ints (1 = dark module, 0 = light module) scannable by iOS Camera & WeChat.
Supports URLs up to 134 UTF-8 bytes.
"""

# Capacities (total data codewords) and ECC codewords per block (1 block for V1..V6 at Level L, except V5/V6 still 1 or 2 blocks)
# Format: version -> (total_data_cw, ecc_cw_per_block, num_blocks, alignment_centers)
_VERSION_SPEC = {
    1: (19, 7, 1, []),
    2: (34, 10, 1, [6, 18]),
    3: (55, 15, 1, [6, 22]),
    4: (80, 20, 1, [6, 26]),
    5: (108, 26, 1, [6, 30]),
    6: (136, 18, 2, [6, 34]),
}

# GF(256) exp/log tables with primitive polynomial 0x11D
_EXP = [0] * 512
_LOG = [0] * 256
_x = 1
for _i in range(255):
    _EXP[_i] = _x
    _LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    _EXP[_i] = _EXP[_i - 255]


def _gf_mul(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return _EXP[_LOG[a] + _LOG[b]]


def _rs_generator_poly(degree: int) -> list:
    poly = [1]
    for i in range(degree):
        next_poly = [0] * (len(poly) + 1)
        root = _EXP[i]
        for j, coeff in enumerate(poly):
            next_poly[j] ^= coeff
            next_poly[j + 1] ^= _gf_mul(coeff, root)
        poly = next_poly
    return poly


def _rs_encode(data: list, ecc_len: int) -> list:
    gen = _rs_generator_poly(ecc_len)
    reg = [0] * ecc_len
    for byte in data:
        factor = byte ^ reg[0]
        reg = reg[1:] + [0]
        if factor != 0:
            for j in range(ecc_len):
                reg[j] ^= _gf_mul(gen[j + 1], factor)
    return reg


def _encode_data_codewords(payload_bytes: bytes):
    n = len(payload_bytes)
    chosen_v = None
    for v in range(1, 7):
        cap = _VERSION_SPEC[v][0]
        # Byte mode header: 4 bits (0100) + 8 bits length (for V1..9) = 12 bits -> max bytes = cap - 2
        if n <= cap - 2:
            chosen_v = v
            break
    if chosen_v is None:
        # Truncate query safely or raise if >134 bytes
        payload_bytes = payload_bytes[:134]
        n = len(payload_bytes)
        chosen_v = 6

    total_data_cw, ecc_cw, num_blocks, _ = _VERSION_SPEC[chosen_v]

    bits = []
    # Mode indicator: Byte mode = 0100
    bits.extend([0, 1, 0, 0])
    # Character count indicator (8 bits for V1..V9)
    for shift in range(7, -1, -1):
        bits.append((n >> shift) & 1)
    # Payload bytes
    for b in payload_bytes:
        for shift in range(7, -1, -1):
            bits.append((b >> shift) & 1)

    max_bits = total_data_cw * 8
    # Terminator up to 4 zeros
    term = min(4, max_bits - len(bits))
    bits.extend([0] * term)
    # Pad to byte boundary
    while len(bits) % 8 != 0:
        bits.append(0)

    codewords = []
    for i in range(0, len(bits), 8):
        val = 0
        for bit in bits[i : i + 8]:
            val = (val << 1) | bit
        codewords.append(val)

    pad_bytes = [0xEC, 0x11]
    idx = 0
    while len(codewords) < total_data_cw:
        codewords.append(pad_bytes[idx % 2])
        idx += 1

    # Split into blocks & compute Reed-Solomon ECC
    block_size = total_data_cw // num_blocks
    data_blocks = []
    ecc_blocks = []
    for b_idx in range(num_blocks):
        blk = codewords[b_idx * block_size : (b_idx + 1) * block_size]
        data_blocks.append(blk)
        ecc_blocks.append(_rs_encode(blk, ecc_cw))

    # Interleave data codewords then ECC codewords
    final_cw = []
    for col in range(block_size):
        for b_idx in range(num_blocks):
            final_cw.append(data_blocks[b_idx][col])
    for col in range(ecc_cw):
        for b_idx in range(num_blocks):
            final_cw.append(ecc_blocks[b_idx][col])

    final_bits = []
    for cw in final_cw:
        for shift in range(7, -1, -1):
            final_bits.append((cw >> shift) & 1)
    # Remainder bits (0 for V1, 7 for V2..V6)
    if chosen_v >= 2:
        final_bits.extend([0] * 7)

    return chosen_v, final_bits


def _format_bits(ecl_bits: int, mask_id: int) -> int:
    # Level L = 01
    data = (ecl_bits << 3) | mask_id
    rem = data << 10
    poly = 0x537
    for i in range(14, 9, -1):
        if (rem >> i) & 1:
            rem ^= poly << (i - 10)
    return ((data << 10) | rem) ^ 0x5412


def _penalty_score(mat: list) -> int:
    size = len(mat)
    score = 0
    # Rule 1: 5+ consecutive modules in row/col
    for r in range(size):
        run_val = mat[r][0]
        run_len = 1
        for c in range(1, size):
            if mat[r][c] == run_val:
                run_len += 1
            else:
                if run_len >= 5:
                    score += 3 + (run_len - 5)
                run_val = mat[r][c]
                run_len = 1
        if run_len >= 5:
            score += 3 + (run_len - 5)

    for c in range(size):
        run_val = mat[0][c]
        run_len = 1
        for r in range(1, size):
            if mat[r][c] == run_val:
                run_len += 1
            else:
                if run_len >= 5:
                    score += 3 + (run_len - 5)
                run_val = mat[r][c]
                run_len = 1
        if run_len >= 5:
            score += 3 + (run_len - 5)

    # Rule 2: 2x2 blocks
    for r in range(size - 1):
        for c in range(size - 1):
            v = mat[r][c]
            if v == mat[r][c + 1] == mat[r + 1][c] == mat[r + 1][c + 1]:
                score += 3

    return score


def generate_qr_matrix(text: str) -> list:
    """Return a square 2D grid of 0/1 ints representing the QR Code for `text`."""
    version, data_bits = _encode_data_codewords(text.encode("utf-8"))
    size = 17 + 4 * version
    _, _, _, align_coords = _VERSION_SPEC[version]

    grid = [[0] * size for _ in range(size)]
    is_func = [[False] * size for _ in range(size)]

    def set_func(r: int, c: int, val: int):
        if 0 <= r < size and 0 <= c < size:
            grid[r][c] = val
            is_func[r][c] = True

    # 1. Finder patterns + separators
    for fr, fc in ((0, 0), (0, size - 7), (size - 7, 0)):
        for dr in range(-1, 8):
            for dc in range(-1, 8):
                rr, cc = fr + dr, fc + dc
                if 0 <= rr < size and 0 <= cc < size:
                    if 0 <= dr <= 6 and 0 <= dc <= 6:
                        on_outer = dr in (0, 6) or dc in (0, 6)
                        on_inner = 2 <= dr <= 4 and 2 <= dc <= 4
                        set_func(rr, cc, 1 if (on_outer or on_inner) else 0)
                    else:
                        set_func(rr, cc, 0)

    # 2. Timing patterns
    for i in range(8, size - 8):
        val = 1 if (i % 2 == 0) else 0
        if not is_func[6][i]:
            set_func(6, i, val)
        if not is_func[i][6]:
            set_func(i, 6, val)

    # 3. Alignment patterns
    for ar in align_coords:
        for ac in align_coords:
            if is_func[ar][ac]:
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    dist = max(abs(dr), abs(dc))
                    set_func(ar + dr, ac + dc, 1 if dist in (0, 2) else 0)

    # 4. Dark module + Reserve format information areas
    set_func(size - 8, 8, 1)
    for i in range(9):
        if i != 6:
            if not is_func[8][i]:
                set_func(8, i, 0)
            if not is_func[i][8]:
                set_func(i, 8, 0)
    for i in range(8):
        set_func(8, size - 1 - i, 0)
        if i < 7:
            set_func(size - 1 - i, 8, 0)

    # 5. Zig-zag upward/downward 2-column data placement
    bit_idx = 0
    upward = True
    col = size - 1
    while col > 0:
        if col == 6:
            col -= 1
        rows = range(size - 1, -1, -1) if upward else range(size)
        for r in rows:
            for dc in (0, -1):
                c = col + dc
                if not is_func[r][c]:
                    bit = data_bits[bit_idx] if bit_idx < len(data_bits) else 0
                    grid[r][c] = bit
                    bit_idx += 1
        upward = not upward
        col -= 2

    # 6. Evaluate masks 0..7 and pick lowest penalty
    mask_fns = [
        lambda r, c: (r + c) % 2 == 0,
        lambda r, c: r % 2 == 0,
        lambda r, c: c % 3 == 0,
        lambda r, c: (r + c) % 3 == 0,
        lambda r, c: ((r // 2) + (c // 3)) % 2 == 0,
        lambda r, c: ((r * c) % 2 + (r * c) % 3) == 0,
        lambda r, c: (((r * c) % 2 + (r * c) % 3) % 2) == 0,
        lambda r, c: (((r + c) % 2 + (r * c) % 3) % 2) == 0,
    ]

    best_mat = None
    best_score = None

    for mask_id, fn in enumerate(mask_fns):
        cand = [row[:] for row in grid]
        for r in range(size):
            for c in range(size):
                if not is_func[r][c] and fn(r, c):
                    cand[r][c] ^= 1

        # Write 15-bit format info (ECC Level L = 0b01)
        fmt = _format_bits(0b01, mask_id)
        # Around top-left
        tl_coords = [
            (8, 0), (8, 1), (8, 2), (8, 3), (8, 4), (8, 5), (8, 7), (8, 8),
            (7, 8), (5, 8), (4, 8), (3, 8), (2, 8), (1, 8), (0, 8),
        ]
        # Split bottom-left & top-right
        tr_bl_coords = [
            (size - 1, 8), (size - 2, 8), (size - 3, 8), (size - 4, 8),
            (size - 5, 8), (size - 6, 8), (size - 7, 8),
            (8, size - 8), (8, size - 7), (8, size - 6), (8, size - 5),
            (8, size - 4), (8, size - 3), (8, size - 2), (8, size - 1),
        ]
        for bit_pos in range(15):
            b = (fmt >> bit_pos) & 1
            r1, c1 = tl_coords[bit_pos]
            r2, c2 = tr_bl_coords[bit_pos]
            cand[r1][c1] = b
            cand[r2][c2] = b

        sc = _penalty_score(cand)
        if best_score is None or sc < best_score:
            best_score = sc
            best_mat = cand

    return best_mat
