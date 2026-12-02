import unittest
from src.ingestion import split_into_chunks, clean_text, process_document

class IngestionTests(unittest.TestCase):
    def test_overlap(self):
        chunks=split_into_chunks('a b c d e f',4,2)
        self.assertEqual([x['text'] for x in chunks],['a b c d','c d e f'])
    def test_empty(self):
        self.assertEqual(split_into_chunks(''),[])
    def test_invalid(self):
        with self.assertRaises(ValueError): split_into_chunks('a',2,2)
    def test_clean(self):
        self.assertEqual(clean_text(' a\n b  '),'a b')
    def test_sample(self):
        self.assertEqual(len(process_document('documents/dns.html')),1)
