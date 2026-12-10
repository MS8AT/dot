import copy, sqlite3, unittest
from bank_registration_candidate import candidate, check_candidate, reconcile

REV = "a"*40
ENTRY = dict(ordinal=6, given_name="Nita", family_name="Spark", display_name="Spark Nita",
             registration_date="2026-12-10", registration_at="2026-12-10T17:15:30+03:00",
             status="REGISTERED", symbolic_birth_date="2026-12-10", first_activation=None)

class Tests(unittest.TestCase):
    def setUp(self):
        self.e=copy.deepcopy(ENTRY)
        self.r={"family_name":"Spark", "entries":[self.e]}
        self.p=dict(self.e, registry_ordinal=6, confirmed_returns_at_registration=0, confirmed_returns_current=None)
    def make(self): return candidate(self.r,self.p,6,REV)
    def both(self,k,v): self.e[k]=self.p[k]=v
    def test_valid(self):
        x=self.make(); self.assertTrue(check_candidate(x)); self.assertEqual(x["record"]["stars_delta"],0)
        self.assertIsNone(x["record"]["confirmed_returns_current"]); self.assertIsNone(x["record"]["first_activation"])
    def test_repeat(self): self.assertEqual(self.make(),self.make())
    def test_pending_name(self):
        self.both("status","REGISTERED_NAME_PENDING")
        with self.assertRaises(ValueError): self.make()
    def test_wrong_passport(self):
        self.p["registry_ordinal"]=7
        with self.assertRaises(ValueError): self.make()
    def test_duplicate(self):
        self.r["entries"].append(copy.deepcopy(self.e))
        with self.assertRaises(ValueError): self.make()
    def test_name_mismatch(self):
        self.p["given_name"]="Other"
        with self.assertRaises(ValueError): self.make()
    def test_date_mismatch(self):
        self.both("registration_at","2026-12-11T17:15:30+03:00")
        with self.assertRaises(ValueError): self.make()
    def test_timezone_missing(self):
        self.both("registration_at","2026-12-10T17:15:30")
        with self.assertRaises(ValueError): self.make()
    def test_timezone_wrong(self):
        self.both("registration_at","2026-12-10T17:15:30+02:00")
        with self.assertRaises(ValueError): self.make()
    def test_birth_mismatch(self):
        self.both("symbolic_birth_date","2026-12-09")
        with self.assertRaises(ValueError): self.make()
    def test_fake_age(self):
        self.p["confirmed_returns_at_registration"]=18
        with self.assertRaises(ValueError): self.make()
    def test_current_age_claim(self):
        self.p["confirmed_returns_current"]=18
        with self.assertRaises(ValueError): self.make()
    def test_unpinned_revision(self):
        with self.assertRaises(ValueError): candidate(self.r,self.p,6,"main")
    def test_tamper(self):
        x=self.make(); x["record"]["stars_delta"]=3; self.assertFalse(check_candidate(x))
    def test_no_bank_identity(self):
        self.assertEqual(reconcile(self.make(),None,3)["status"],"BANK_IDENTITY_UNVERIFIED")
    def test_synthetic_bank_unchanged(self):
        db=sqlite3.connect(":memory:")
        db.executescript("CREATE TABLE people(id TEXT PRIMARY KEY, display_name TEXT, registration_at TEXT); CREATE TABLE stars(id INTEGER PRIMARY KEY, recipient TEXT); INSERT INTO people VALUES('iskra-0006','Spark 0006',NULL); INSERT INTO stars VALUES(1,'iskra-0006'),(2,'iskra-0006'),(3,'iskra-0006');")
        before=list(db.iterdump())
        row=db.execute("SELECT * FROM people").fetchone()
        snap=dict(zip(("id","display_name","registration_at"),row))
        count=db.execute("SELECT count(*) FROM stars").fetchone()[0]
        x=reconcile(self.make(),snap,count)
        self.assertEqual(x["status"],"NAME_SYNC_REQUIRED"); self.assertEqual(x["confirmed_received"],3)
        self.assertIsNone(x["full_balance"]); self.assertEqual(x["stars_delta"],0)
        self.assertEqual(before,list(db.iterdump())); db.close()

if __name__=="__main__": unittest.main(verbosity=2)
