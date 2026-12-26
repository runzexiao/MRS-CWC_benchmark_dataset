"""Numbers printed in Tables II and III of arXiv:2503.11461v1."""
METRICS = ("NSR", "NCR", "NEF", "NEC")
DECIMALS = {"NSR": 1, "NCR": 1, "NEF": 3, "NEC": 1}
LABELS = {
    "my_method": "MRS-CWC + TDT",
    "my_method_pathplan": "MRS-CWC + A*",
    "motorized_joint": "MRS-MJ + TDT",
    "motorized_joint_pathplan": "MRS-MJ + A*",
    "constantly_soft": "MRS-CS + TDT",
    "constantly_soft_pathplan": "MRS-CS + A*",
    "distribute": "MRS-D + TDT",
    "distribute_pathplan": "MRS-D + A*",
}
PAPER = {
    "lessthan30": {
        "my_method": (96.0, 98.2, 0.775, 269.0),
        "my_method_pathplan": (94.0, 97.5, 0.755, 277.1),
        "motorized_joint": (94.0, 97.7, 0.701, 267.6),
        "motorized_joint_pathplan": (92.0, 97.4, 0.707, 258.9),
        "constantly_soft": (88.0, 93.4, 0.723, 261.8),
        "constantly_soft_pathplan": (94.0, 96.4, 0.753, 273.6),
        "distribute": (62.0, 79.1, 0.531, 286.0),
        "distribute_pathplan": (64.0, 80.1, 0.539, 409.0),
    },
    "morethan30": {
        "my_method": (74.0, 90.3, 0.336, 754.5),
        "my_method_pathplan": (78.0, 88.6, 0.371, 639.7),
        "motorized_joint": (38.0, 67.8, 0.200, 3332.5),
        "motorized_joint_pathplan": (52.0, 73.2, 0.248, 2711.3),
        "constantly_soft": (40.0, 73.8, 0.253, 1797.3),
        "constantly_soft_pathplan": (48.0, 69.5, 0.273, 2340.5),
        "distribute": (0.0, 20.4, 0.054, 6530.0),
        "distribute_pathplan": (0.0, 20.6, 0.046, 8909.7),
    },
}
