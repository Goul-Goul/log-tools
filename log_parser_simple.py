# log_parser_simple.py

# 1. Ouvrir le fichier
with open("sample.log", "r") as f:
    lines = f.readlines()

# 2. Initialiser les compteurs
error_count = 0
warning_count = 0

# 3. Parcourir chaque ligne
for line in lines:
    line = line.strip()  # enlever les espaces en début/fin
    if "ERROR" in line:
        error_count += 1
    if "WARNING" in line:
        warning_count += 1

# 4. Afficher le résultat
print("Nombre d'ERROR :", error_count)
print("Nombre de WARNING :", warning_count)
