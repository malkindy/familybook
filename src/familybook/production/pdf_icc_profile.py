"""Bounded ICC binary envelope checks; not a colour transform validator."""
import struct


def validate_icc_profile(data: bytes, components: int | None) -> tuple[str, ...]:
    issues = []
    if len(data) < 132:
        return ('ICC header or tag count truncated',)
    if int.from_bytes(data[:4], 'big') != len(data):
        issues.append('ICC declared size mismatch')
    if data[36:40] != b'acsp':
        issues.append('Invalid ICC signature')
    if data[8] not in (2, 4):
        issues.append('Unsupported ICC major version')
    if data[12:16] not in (b'prtr', b'mntr', b'scnr', b'spac'):
        issues.append('Unsupported ICC device profile class')
    channels = {b'GRAY': 1, b'RGB ': 3, b'CMYK': 4}
    expected = channels.get(data[16:20])
    if expected is None:
        issues.append('Unsupported ICC colour space')
    elif type(components) is not int or components != expected:
        issues.append('ICC colour space and PDF N mismatch')
    if data[20:24] not in (b'XYZ ', b'Lab '):
        issues.append('Invalid ICC PCS')
    count = int.from_bytes(data[128:132], 'big')
    end = 132 + count * 12
    if not count or end > len(data):
        issues.append('Invalid ICC tag table size')
        return tuple(issues)
    seen = set()
    ranges = set()
    for signature, offset, size in struct.iter_unpack('>4sII', data[132:end]):
        if signature in seen:
            issues.append('Duplicate ICC tag signature')
        seen.add(signature)
        if offset % 4 or offset < end or size < 8 or offset + size > len(data):
            issues.append('Invalid ICC tag data bounds')
        else:
            ranges.add((offset, offset + size))
    previous_end = 0
    for start, stop in sorted(ranges):
        if start < previous_end:
            issues.append('Overlapping ICC tag data')
        previous_end = max(previous_end, stop)
    return tuple(dict.fromkeys(issues))
