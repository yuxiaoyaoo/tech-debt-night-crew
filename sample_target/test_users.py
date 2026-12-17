import unittest
from users import valid_email, valid_username, is_admin, display_name, hash_password, age_group


class T(unittest.TestCase):
    def test_email(self):
        self.assertTrue(valid_email("a@b.com"))
        self.assertFalse(valid_email(None))
        self.assertFalse(valid_email("a@b"))

    def test_username(self):
        self.assertTrue(valid_username("abc"))
        self.assertFalse(valid_username("ab"))
        self.assertFalse(valid_username(None))

    def test_admin(self):
        self.assertTrue(is_admin({"admin": True}))
        self.assertFalse(is_admin({}))

    def test_display(self):
        self.assertEqual(display_name({"name": " Jo "}), "Jo")
        self.assertEqual(display_name({"email": "a@b.com"}), "a@b.com")

    def test_hash(self):
        self.assertEqual(len(hash_password("pw")), 64)
        self.assertNotEqual(hash_password("pw", "s"), hash_password("pw"))

    def test_age(self):
        self.assertEqual(age_group(5), "child")
        self.assertEqual(age_group(30), "adult")
        self.assertEqual(age_group(90), "senior")
