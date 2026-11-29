"""Issue 51: admit the accepted NPC profile without weakening copy guards."""
import unittest

import fefw_core as core
import unit_entries as entries
import story_start
from test_unit_entries import fixture


CASTOR = core.id_hash('PID_カストール')


class CastorTest(unittest.TestCase):
    def test_add_accepted_profile_preserves_party_and_unrelated_blocks(self):
        f = fixture(equipped=True)
        before = bytes(f.payload)
        blocks = story_start.normalized_blocks(f)
        units = [f.tree().copy_object(f.tree().node_at(u.start), 0) for u in f.units()]
        g = core.SaveFile(entries.add(f, CASTOR))
        u, gear = entries.roster(g)[-1]
        self.assertEqual(u.person, CASTOR)
        self.assertEqual(u.klass, core.id_hash('JID_ガーディアン'))
        self.assertEqual(g.payload[u.level_off], 1)
        self.assertEqual(g.u16(u.hp_off), 25)
        self.assertEqual(u.items, [core.id_hash('IID_氷の救世の槍')])
        self.assertEqual(u.masteries, [(0, 20), (1, 35), (9, 20), (12, 20)])
        self.assertIsNone(gear.ride)
        self.assertIsNone(gear.legion)
        self.assertEqual(gear.unit_number, 13)
        self.assertEqual([g.tree().copy_object(g.tree().node_at(v.start), 0)
                          for v in g.units()[:-1]], units)
        after = story_start.normalized_blocks(g)
        for key in blocks.keys() - {'UnitPool', 'GameUserData'}:
            self.assertEqual(after[key], blocks[key])
        expected = dict(entries.flag_values(f))
        for key in ('加入_カストール', '面識_カストール'):
            expected[core.id_hash(key)] = 1
        self.assertEqual(entries.flag_values(g), expected)
        self.assertEqual(entries.status(g, CASTOR), 'Already in party')
        self.assertEqual(bytes(f.payload), before)
        with self.assertRaises(core.SaveError):
            entries.add(g, CASTOR)

    def test_scenario_aliases_block_duplicate_creation_and_copy(self):
        aliases = entries.catalog()[CASTOR]['aliases']
        self.assertEqual(len(aliases), 6)
        src = fixture(((CASTOR, 12),))
        for alias in aliases:
            with self.subTest(alias=alias):
                f = fixture(((int(alias, 16), 12),))
                before = bytes(f.payload)
                self.assertEqual(entries.canonical(int(alias, 16)), CASTOR)
                with self.assertRaises(core.SaveError):
                    entries.add(f, CASTOR)
                with self.assertRaises(core.SaveError):
                    entries.copy_in(src, src.units()[0], f)
                self.assertEqual(bytes(f.payload), before)

    def test_free_time_copy_preserves_accepted_loadout_and_reallocates_number(self):
        src = core.SaveFile(entries.add(fixture(), CASTOR))
        dst = fixture(((core.id_hash('PID_カイ'), 13),))
        g = core.SaveFile(entries.copy_in(src, src.units()[-1], dst))
        u, gear = entries.roster(g)[-1]
        self.assertEqual(u.person, CASTOR)
        self.assertEqual(u.items, [core.id_hash('IID_氷の救世の槍')])
        self.assertEqual(gear.unit_number, 14)
