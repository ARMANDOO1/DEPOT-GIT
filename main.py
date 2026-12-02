def supprimer_tache(taches):
    if not taches:
        print("Aucune tâche à supprimer.")
        return
    for i, t in enumerate(taches, 1):
        print(f"{i}. {t}")
    try:
        numero = int(input("Numéro de la tâche à supprimer : "))
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        return
    if numero < 1 or numero > len(taches):
        print("Ce numéro de tâche n'existe pas.")
        return
    confirmation = input(f"Supprimer « {taches[numero - 1]} » ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")