"""Model kutadigan ustunlarni tayyorlaydi. Notebook, sahifa.py va api.py shu fayldan foydalanadi."""
import numpy as np

KIRISH = ["rooms", "size", "level", "max_levels", "lat", "lng"]
MARKAZ = (41.3111, 69.2797)  # Amir Temur xiyoboni


def ustun_yasa(X):
    X = X[KIRISH].astype(float).copy()
    X["m2_xona"] = X["size"] / X["rooms"]                      # bitta xonaga necha m2
    X["qavat_nisbat"] = X["level"] / X["max_levels"]           # 1.0 = eng yuqori qavat
    X["birinchi_qavat"] = (X["level"] == 1).astype(float)
    X["oxirgi_qavat"] = (X["level"] == X["max_levels"]).astype(float)
    X["markaz_km"] = np.hypot((X["lat"] - MARKAZ[0]) * 111.2,  # markazgacha masofa, km
                              (X["lng"] - MARKAZ[1]) * 83.5)
    return X
