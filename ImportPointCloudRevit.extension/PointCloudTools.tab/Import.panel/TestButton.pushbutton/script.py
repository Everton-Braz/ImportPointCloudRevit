# -*- coding: utf-8 -*-
"""Test Button - Simple test"""

__title__ = "Test\nButton"
__author__ = "Point Cloud Tools Team"
__doc__ = "Simple test button"

# Import pyRevit modules
from pyrevit import forms

# Simple test - just show a message
forms.alert("Test button is working!", title="Test Button")
