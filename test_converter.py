# -*- coding: utf-8 -*-
"""
Created on Mon Jun  1 13:14:25 2026

@author: Matrix Computer
"""

# test_converter.py
import unittest
import converter
class testMyconverter(unittest.TestCase):
    def test_cm_to_m(self):
        self.assertEqual(converter.cm_to_m(100), 1.0)
        self.assertEqual(converter.cm_to_m(0), 0.0)
        
if __name__=='__main__' :  
     unittest.main()     