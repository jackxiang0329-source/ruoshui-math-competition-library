import unittest
from check_migration_access import access, compare


class AccessTests(unittest.TestCase):
    def test_subset(self):
        self.assertEqual(compare(('owner', {'owner': 4, 'a': 2}, []), ('owner', {'owner': 4, 'a': 0}, []))['target_accounts'], 2)

    def test_expansion(self):
        for target in [('owner', {'owner': 4, 'b': 0}, []), ('owner', {'owner': 4, 'a': 2}, []), ('owner', {'owner': 4}, [{}]), ('other', {'other': 4}, [])]:
            with self.subTest(target=target), self.assertRaises(ValueError):
                compare(('owner', {'owner': 4, 'a': 0}, []), target)

    def test_metadata(self):
        meta = {'private': True, 'visibility': 'private', 'owner': {'type': 'User', 'login': 'Owner'}, 'permissions': {'admin': True}}
        def fake(endpoint, pages=False):
            if '/collaborators?' in endpoint:
                self.assertTrue(pages)
                return [{'login': 'Guest', 'role_name': 'read'}]
            if '/invitations?' in endpoint:
                self.assertTrue(pages)
                return []
            return meta
        self.assertEqual(access('Owner/example', fake), ('owner', {'owner': 4, 'guest': 0}, []))
        for field, value in [('visibility', 'public'), ('permissions', {'admin': False}), ('owner', {'type': 'Organization', 'login': 'Owner'})]:
            original = meta[field]
            meta[field] = value
            with self.assertRaises(ValueError):
                access('Owner/example', fake)
            meta[field] = original

    def test_unknown_role(self):
        def fake(endpoint, pages=False):
            if '/collaborators?' in endpoint:
                return [{'login': 'Guest', 'role_name': 'custom'}]
            return {'private': True, 'visibility': 'private', 'owner': {'type': 'User', 'login': 'Owner'}, 'permissions': {'admin': True}}
        with self.assertRaises(ValueError):
            access('Owner/example', fake)


if __name__ == '__main__':
    unittest.main()
