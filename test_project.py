import unittest
from intelligence import audit
from build import train,profile
class Tests(unittest.TestCase):
    def test_unknown(self):
        self.assertEqual(audit('Python','PMP required')['requirements'][0]['review'],['pmp'])
    def test_empty(self):
        self.assertTrue(audit('','')['check_extraction'])
    def test_profile(self):
        models=train(profile['evidence'])
        for term,idx in [('python',0),('database',1),('guardian',2),('vendors',3)]:
            self.assertEqual(max(range(len(models)),key=lambda i:models[i][term]),idx)
