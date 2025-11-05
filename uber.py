import numpy as np

vehicules = [
    {"id": 1, "position": np.array([0, 0]), "disponible": True},
    {"id": 2, "position": np.array([5, 2]), "disponible": True},
    {"id": 3, "position": np.array([3, 8]), "disponible": True},
]

clients_en_attente = [
    {"id_client": 101, "position": np.array([1, 1])},
    {"id_client": 102, "position": np.array([6, 3])},
    {"id_client": 103, "position": np.array([2, 10])},
]

def calculer_distance(pos1, pos2):
    distance = np.linalg.norm(pos1 - pos2)
    return distance

assignations = []

for client in clients_en_attente:

    vehicules_dispos = [i for i in vehicules if i["disponible"]]

    if not vehicules_dispos:
        print("Aucun véhicule disponible !")
        break

    distances = map(lambda i: calculer_distance(client["position"], i["position"]), vehicules_dispos)

    couples = list(zip(distances, vehicules_dispos))

    dist_min, vehicule_elu = min(couples, key=lambda x: x[0])

    print(f"Client {client['id_client']} -> Véhicule {vehicule_elu['id']}")

    assignations.append((client["id_client"], vehicule_elu["id"]))

    for i in vehicules:
        if i["id"] == vehicule_elu["id"]:
            i["disponible"] = False
            break
