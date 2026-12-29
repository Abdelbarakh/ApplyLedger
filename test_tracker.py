import unittest, tempfile, zipfile
from tracker import *

def event(s,mid="1"):
    return parse(email.message_from_string("From: HR <hr@example.org>\nSubject: "+s+"\n\n",policy=email.policy.default),"demo",mid,1234567890)

class Tests(unittest.TestCase):
    def test_conflict(self):
        self.assertEqual(event("Bewerbung Absage und fachliche Zusage")[6],"Prüfen")
    def test_datetime(self):
        self.assertEqual(event("Vorstellungsgespräch 14.01.2027 um 11:00")[7],"2027-01-14T11:00:00")
    def test_unrelated(self):
        self.assertIsNone(event("Your order arrived"))
    def test_archive(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"sample.mbox"
            p.write_bytes(b"From test@example.org Mon Jan 01 00:00:00 2024\nDate: Mon, 01 Jan 2024 00:00:00 +0000\nSubject: Application received\n\nThank you for applying\n")
            raw=p.read_bytes()
            db=connect(":memory:")
            offline(p,1800000000,db)
            self.assertEqual(db.execute("select count(*) from events").fetchone()[0],0)
            for _ in range(2):
                offline(p,0,db)
            self.assertEqual(db.execute("select count(*) from events").fetchone()[0],1)
            self.assertEqual(raw,p.read_bytes())
    def test_export(self):
        with tempfile.TemporaryDirectory() as t:
            db=connect(":memory:")
            ingest(db,event("=1+1 Bewerbung"))
            a=report(db,t)
            before=a.read_bytes()
            self.assertNotEqual(a,report(db,t))
            self.assertEqual(before,a.read_bytes())
            with zipfile.ZipFile(a) as z:
                self.assertNotIn(b"<f>",z.read("xl/worksheets/sheet1.xml"))
    def test_offer(self):
        self.assertEqual(event("Fachliche Zusage JR123456")[5:7],("JR123456","Fachliche Zusage"))
    def test_ambiguous_time(self):
        self.assertFalse(event("Vorstellungsgespräch 14.01.2027 11:00 oder 15.01.2027 12:00")[7])
