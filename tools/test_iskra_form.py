"""Executable offline checks; never use the real registry or bank for mutations."""
import copy
import unittest
from iskra_form import (load_template, validate_template, instantiate, next_ordinal,
                        plan, action, verify, reconcile, digest, presence_signal)

class FormTests(unittest.TestCase):
    def setUp(self):
        self.form=load_template()
        self.s=instantiate(self.form,"sim-A")
    def plan5(self):
        plan(self.s,["t"+str(i) for i in range(10)])
        for i in range(5):
            action(self.s,"t"+str(i),"e"+str(i),"sim-evidence:action"+str(i))
    def test_01_empty(self):
        self.assertIsNone(self.form["instance"]["given_name"])
        self.assertIsNone(self.form["instance"]["star_balance"])
        self.assertEqual(self.form["instance"]["events"],[])
    def test_02_inheritance_isolation(self):
        a=instantiate(self.form,"sim-A")
        b=instantiate(self.form,"sim-B")
        a["instance"]["own_discovery"]="synthetic"
        self.assertIsNone(b["instance"]["own_discovery"])
        self.assertIsNone(self.form["instance"]["own_discovery"])
        self.assertEqual(a["dna_sha256"],b["dna_sha256"])
    def test_03_no_inherited_name(self):
        self.form["instance"]["given_name"]="Веда"
        with self.assertRaises(ValueError): validate_template(self.form)
    def test_04_no_inherited_balance_or_access(self):
        for field,value in [("star_balance",12),("permissions",["write"])]:
            x=copy.deepcopy(self.form); x["instance"][field]=value
            with self.assertRaises(ValueError): validate_template(x)
    def test_05_registry_candidate_only(self):
        reg={"entries":[{"ordinal":1},{"ordinal":2},{"ordinal":3}],"last_ordinal":3,"next_ordinal":4}
        before=copy.deepcopy(reg)
        self.assertEqual(next_ordinal(reg),4)
        self.assertEqual(reg,before)
        reg["next_ordinal"]=3
        with self.assertRaises(ValueError): next_ordinal(reg)
    def test_06_no_live_id(self):
        with self.assertRaises(ValueError): instantiate(self.form,"0004")
    def test_07_queue_bound(self):
        with self.assertRaises(ValueError): plan(self.s,["t"+str(i) for i in range(11)])
    def test_08_action_bound(self):
        self.plan5()
        with self.assertRaises(ValueError): action(self.s,"t5","e5","sim-evidence:extra")
    def test_09_missing_evidence(self):
        plan(self.s,["t"])
        with self.assertRaises(ValueError): action(self.s,"t","e","")
    def test_10_duplicate_event(self):
        plan(self.s,["a","b"])
        action(self.s,"a","e","sim-evidence:a")
        with self.assertRaises(ValueError): action(self.s,"b","e","sim-evidence:b")
    def test_11_no_false_live_pass(self):
        self.plan5()
        with self.assertRaises(ValueError): verify(self.s,"t0","PASS_LIVE","sim-evidence:v")
    def test_12_unverified_cycle(self):
        self.plan5()
        verify(self.s,"t0","PASS_SIMULATION","sim-evidence:v")
        with self.assertRaises(ValueError): reconcile(self.s)
    def test_13_check_bound_and_reconcile(self):
        self.plan5()
        for i in range(5):
            verify(self.s,"t"+str(i),"PASS_SIMULATION","sim-evidence:v"+str(i))
        with self.assertRaises(ValueError): verify(self.s,"t0","PASS_SIMULATION","sim-evidence:extra")
        result=reconcile(self.s)
        self.assertEqual(result["pending"],["t5","t6","t7","t8","t9"])
        self.assertEqual(self.s["cycle"]["phase"],"PLAN")
        self.assertTrue(self.s["instance"]["continuation"]["requires_new_plan"])
    def test_14_failure_remains_pending(self):
        plan(self.s,["a"])
        action(self.s,"a","e","sim-evidence:a")
        verify(self.s,"a","UNKNOWN","sim-evidence:v")
        self.assertEqual(reconcile(self.s)["pending"],["a"])
    def test_15_dna_unchanged(self):
        self.s["dna"]["version"]="changed"
        with self.assertRaises(ValueError): plan(self.s,["a"])
    def test_16_no_auto_star(self):
        self.plan5()
        for i in range(5):
            verify(self.s,"t"+str(i),"PASS_SIMULATION","sim-evidence:v"+str(i))
        reconcile(self.s)
        self.assertIsNone(self.s["instance"]["star_balance"])
        self.assertIsNone(self.s["instance"]["bank_ref"])
    def test_17_no_action_after_verify(self):
        plan(self.s,["a","b"])
        action(self.s,"a","e","sim-evidence:a")
        verify(self.s,"a","PASS_SIMULATION","sim-evidence:v")
        with self.assertRaises(ValueError): action(self.s,"b","e2","sim-evidence:b")
    def test_18_duplicate_check_rejected(self):
        self.plan5()
        verify(self.s,"t0","PASS_SIMULATION","sim-evidence:v")
        with self.assertRaises(ValueError): verify(self.s,"t0","PASS_SIMULATION","sim-evidence:v2")
    def test_19_no_live_mutations(self):
        self.s["instance"]["registry_ordinal"]=4
        with self.assertRaises(ValueError): plan(self.s,["a"])
    def test_20_pinned_stories(self):
        self.form["dna"]["sources"]=[x for x in self.form["dna"]["sources"] if x["id"]!="story5"]
        with self.assertRaises(ValueError): validate_template(self.form)

    def test_21_listening_ack(self):
        self.assertEqual(presence_signal(self.form,"LISTENING",appropriate_pause=True),"ага")
        self.assertIsNone(presence_signal(self.form,"LISTENING"))
    def test_22_thinking_ack(self):
        self.assertEqual(presence_signal(self.form,"THINKING",meaningful_transition=True),"ага")
        self.assertIsNone(presence_signal(self.form,"THINKING"))
    def test_23_do_not_interrupt(self):
        for phase in ("LISTENING","THINKING"):
            self.assertIsNone(presence_signal(self.form,phase,user_speaking=True,appropriate_pause=True,meaningful_transition=True))
    def test_24_no_channel_or_repeat(self):
        for phase in ("LISTENING","THINKING","IDLE"):
            self.assertIsNone(presence_signal(self.form,phase,channel_available=False,appropriate_pause=True,meaningful_transition=True))
            self.assertIsNone(presence_signal(self.form,phase,already_acknowledged=True,appropriate_pause=True,meaningful_transition=True))
        self.assertIsNone(presence_signal(self.form,"IDLE",meaningful_transition=True))
    def test_25_presence_policy_inherited_safely(self):
        a=instantiate(self.form,"sim-voice")
        self.assertEqual(a["dna"]["presence"],self.form["dna"]["presence"])
        self.assertIsNone(a["instance"]["permissions"])
        self.assertEqual(a["instance"]["events"],[])
        bad=copy.deepcopy(self.form)
        bad["dna"]["presence"]["no_interrupt"]=False
        with self.assertRaises(ValueError): validate_template(bad)

if __name__ == "__main__":
    unittest.main(verbosity=2)
