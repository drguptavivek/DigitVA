"""Phone-code shapes (docs/policy/case-numbers.md decision 3, digitva-awv5d):
codes skip I, L, O and S; new unit codes never take one letter and 4 digits."""
import unittest

from app.models.map_case_number_aliases import DEVICE_CODE_LETTERS, DEVICE_CODE_RE
from app.services.org_common import OrganizationError, normalize_unit_code


class PhoneCodeShapeTests(unittest.TestCase):
    def test_device_codes_skip_i_l_o_and_s(self):
        self.assertTrue(DEVICE_CODE_RE.match("K4821"))
        self.assertEqual(len(DEVICE_CODE_LETTERS), 22)
        self.assertFalse(set("ILOS") & set(DEVICE_CODE_LETTERS))
        for letter in DEVICE_CODE_LETTERS:
            self.assertTrue(DEVICE_CODE_RE.match(f"{letter}0000"), letter)
        for code in ("I4821", "O4821", "L4821", "S1000", "K482", "K48210", "KK482"):
            self.assertIsNone(DEVICE_CODE_RE.match(code), code)

    def test_unit_codes_of_the_phone_shape_are_refused(self):
        self.assertEqual(normalize_unit_code(" phc01 "), "PHC01")
        self.assertEqual(normalize_unit_code("K48210"), "K48210")
        for raw in ("K4821", "k4821", "I0001"):
            with self.assertRaises(OrganizationError):
                normalize_unit_code(raw)

    def test_training_session_codes_are_never_device_codes(self):
        # Sessions are S001, S002, ... S1000 on: S is no phone code's letter.
        self.assertIsNone(DEVICE_CODE_RE.match(f"S{1000:03d}"))
