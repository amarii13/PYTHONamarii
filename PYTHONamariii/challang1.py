import tkinter as tk
from tkinter import messagebox

# symbol, name, atomic number, grid row, grid column
ELEMENTS = [
    ("H",  "Hydrogen",  1,  1, 1),  ("He", "Helium",    2,  1, 18),
    ("Li", "Lithium",   3,  2, 1),  ("Be", "Beryllium", 4,  2, 2),
    ("B",  "Boron",     5,  2, 13), ("C",  "Carbon",    6,  2, 14),
    ("N",  "Nitrogen",  7,  2, 15), ("O",  "Oxygen",    8,  2, 16),
    ("F",  "Fluorine",  9,  2, 17), ("Ne", "Neon",     10,  2, 18),
    ("Na", "Sodium",   11,  3, 1),  ("Mg", "Magnesium", 12,  3, 2),
    ("Al", "Aluminium",13,  3, 13), ("Si", "Silicon",  14,  3, 14),
    ("P",  "Phosphorus",15, 3, 15), ("S",  "Sulfur",   16,  3, 16),
    ("Cl", "Chlorine", 17,  3, 17), ("Ar", "Argon",    18,  3, 18),
    ("K",  "Potassium",19,  4, 1),  ("Ca", "Calcium",  20,  4, 2),
    ("Sc", "Scandium", 21,  4, 3),  ("Ti", "Titanium", 22,  4, 4),
    ("V",  "Vanadium", 23,  4, 5),  ("Cr", "Chromium", 24,  4, 6),
    ("Mn", "Manganese",25,  4, 7),  ("Fe", "Iron",     26,  4, 8),
    ("Co", "Cobalt",   27,  4, 9),  ("Ni", "Nickel",   28,  4, 10),
    ("Cu", "Copper",   29,  4, 11), ("Zn", "Zinc",     30,  4, 12),
    ("Ga", "Gallium",  31,  4, 13), ("Ge", "Germanium",32,  4, 14),
    ("As", "Arsenic",  33,  4, 15), ("Se", "Selenium", 34,  4, 16),
    ("Br", "Bromine",  35,  4, 17), ("Kr", "Krypton",  36,  4, 18),
]

# Colour by group, so the layout reads like a real table.
GROUP_COLOURS = {
    "nonmetal":     "#a8e6a3",
    "noble_gas":    "#c9b6f0",
    "alkali":       "#f7a8a8",
    "alkaline":     "#f7d6a8",
    "metalloid":    "#a8d8f7",
    "halogen":      "#f7c9e3",
    "transition":   "#d9d9d9",
    "post_transition": "#bfe3d9",
}

CATEGORY = {
    "H": "nonmetal", "He": "noble_gas",
    "Li": "alkali", "Na": "alkali", "K": "alkali",
    "Be": "alkaline", "Mg": "alkaline", "Ca": "alkaline",
    "B": "metalloid", "Si": "metalloid", "Ge": "metalloid", "As": "metalloid",
    "C": "nonmetal", "N": "nonmetal", "O": "nonmetal", "P": "nonmetal",
    "S": "nonmetal", "Se": "nonmetal",
    "F": "halogen", "Cl": "halogen", "Br": "halogen",
    "Ne": "noble_gas", "Ar": "noble_gas", "Kr": "noble_gas",
    "Al": "post_transition", "Ga": "post_transition",
    "Sc": "transition", "Ti": "transition", "V": "transition",
    "Cr": "transition", "Mn": "transition", "Fe": "transition",
    "Co": "transition", "Ni": "transition", "Cu": "transition",
    "Zn": "transition",
}


def show_element(symbol, name, number):
    messagebox.showinfo("Element", f"{name}\nAtomic number: {number}")


def build_table(root):
    for symbol, name, number, row, column in ELEMENTS:
        colour = GROUP_COLOURS[CATEGORY[symbol]]

        cell = tk.Button()
        root,
      
