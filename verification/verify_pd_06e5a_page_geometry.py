from familybook.production.pdf_page_geometry import normalize_box, valid_box
from familybook.production.compliance_checker import ProductionComplianceChecker


def main():
    trim = (10, 20, 110, 220)
    bleed = (9, 18, 113, 224)
    checker = ProductionComplianceChecker()
    for rotation, expected in [(0, (1, 2, 3, 4)), (90, (2, 3, 4, 1)),
                               (180, (3, 4, 1, 2)), (270, (4, 1, 2, 3))]:
        t = normalize_box(trim, 2, rotation)
        b = normalize_box(bleed, 2, rotation)
        assert valid_box(t) and checker._box_contains(b, t)
        actual = checker._bleed_mm(t, b)
        for side, value in zip(('LEFT', 'BOTTOM', 'RIGHT', 'TOP'), expected):
            assert abs(actual['BLEED_' + side] - value * 2 * 25.4 / 72) < 1e-9
        assert t[2] - t[0] == (400 if rotation % 180 else 200)
        print(f'[PASS] Rotation {rotation}: physical dimensions and directional bleed')
    for raw, unit, rotation in [(None, 1, 0), ((0, 0, 0, 1), 1, 0),
                                (trim, 0, 0), (trim, 1, 45),
                                ((0, 0, float('nan'), 1), 1, 0)]:
        assert normalize_box(raw, unit, rotation) is None
    print('[PASS] Missing and malformed geometry rejected')


if __name__ == '__main__':
    main()
