seuil = 10
notes = []

while True:
    entree = input("Entrez une note ou 'stop' : ").strip()
    if entree.lower() == "stop":
        break
    try:
        note = float(entree.replace(",", "."))
    except ValueError:
        print("Valeur incorrecte, merci d'entrer un nombre.")
        continue
    if 0 <= note <= 20:
        notes.append(note)
    else:
        print("La note doit être entre 0 et 20.")

if not notes:
    print("Aucune note saisie.")

for index, note in enumerate(notes, start=1):
    statut = "Admis" if note >= seuil else "Refusé"
    print(f"Étudiant {index} : note {note} → {statut}")
