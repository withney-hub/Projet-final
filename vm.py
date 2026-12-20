from dataclasses import dataclass, field
from enum import Enum


# La pile contient des nombres(float)
@dataclass
class Nombre:
    valeur: float

    def __post_init__(self) -> None:
        # int ou float accepté, mais pas bool
        # si un autre type : lever une erreur
        if isinstance(self.valeur, (int, float)) and not isinstance(self.valeur, bool):
            self.valeur = float(self.valeur)  # on convertit
        else:
            raise TypeError("Un nombre est attendu.")  # lever TypeError


# print(Nombre(2).valeur)
# print(Nombre(2.5).valeur)
# print(float (True))
# print(Nombre("deux"))


# La pile contient des chaines de caracteres(str)
@dataclass
class Texte:
    valeur: str

    def __post_init__(self) -> None:
        # si ce n'est pas de type str : lever erreur
        if not isinstance(self.valeur, str):
            raise TypeError("Un texte est attendu.")


# print(Texte(1).valeur) #=> non
# print(Texte("deux").valeur) #=> oui


# La pile contient des booleen(bool)
@dataclass
class Booleen:
    valeur: bool

    def __post_init__(self) -> None:
        # si ce n'est pas de type bool
        # lever erreur
        if not isinstance(self.valeur, bool):
            raise TypeError("Un booléen est attendu.")


# print(Booleen(True).valeur)


# les types que Valeur peut prendre
type Valeur = Nombre | Texte | Booleen


## 2. Les codes d'opération : les différentes opérations qu'on peut faire
class CodeOperation(Enum):
    CHARGER_CONSTANTE = "charger_constante"
    ADDITION = "addition"
    SOUSTRACTION = "soustraction"
    MULTIPLICATION = "multiplication"
    DIVISION = "division"
    EGAL = "egal"
    NON = "non"
    RETIRER = "retirer"


# Instruction : l'action à faire (parmi les 8 possibles), et voici le détail (l'opérande) si besoin"
@dataclass
class Instruction:
    code: CodeOperation
    operande: int | None = None

    def __post_init__(self) -> None:
        # si cette instruction est de type “charger une constante” : on veut recevoir un entier positif
        if self.code == CodeOperation.CHARGER_CONSTANTE:
            if (
                not isinstance(self.operande, int) 
                or isinstance(self.operande, bool)
                or self.operande < 0
            ):
                raise ValueError("Opérande invalide.")

        # sinon (si c'est de type addition, soustraction par exemple...) : l'operande 'doit' être None
        else:
            if self.operande is not None:  #
                raise ValueError("Opérande invalide.")
            else:
                self.operande = None


# print(Instruction(CodeOperation.CHARGER_CONSTANTE, 0).operande)  # additionne 0
# print(Instruction(CodeOperation.ADDITION).operande)


# instructions = la liste qui contient toutes les lignes du programme.
# Instruction = une ligne du programme
@dataclass
class Programme:
    instructions: list[Instruction]
    constantes: list[Valeur]

    def __post_init__(self) -> None:
        # parcourir les éléments de la liste instructions
        # si ces éléments ne sont pas de la classe Instructions => lever erreur
        for instruct in self.instructions:
            if not isinstance(instruct, Instruction):
                raise TypeError("Instruction invalide.")

        # Idem pour les constantes
        for const in self.constantes:
            if not isinstance(const, (Nombre, Texte, Booleen)):
                raise TypeError("Constante invalide.")

        self.instructions = self.instructions.copy()
        self.constantes = self.constantes.copy()


# MachineVirtuelle : C'est elle qui prend les instructions (le programme)
#                    et qui les transforme en actions concrètes (les calculs)
# default_factory : crée une nouvelle liste vide pour chaque machine
@dataclass
class MachineVirtuelle:
    programme: Programme
    pile_valeurs: list[Valeur] = field(default_factory=list)
    dernier_resultat: Valeur | None = None

    # ajouter une valeur a la fin de la pile
    def empiler(self, valeur: Valeur) -> None:
        self.pile_valeurs.append(valeur)

    # retirer et retourner la dernière valeur
    def depiler(self) -> Valeur:
        if len(self.pile_valeurs) == 0:
            raise IndexError("Pile de valeurs vide.")
        elif len(self.pile_valeurs) > 0:
            return self.pile_valeurs.pop()

    # executer_instruction: faire le calcul
    # self.programme : contient les instructions et les constantes(valeur = nombre, texte, booleen)
    # Toutes les opérations binaires doivent dépiler dans cet ordre : "droite" puis "gauche"
    def executer_instruction(self, instruction: Instruction) -> None:

        match instruction.code:
            case CodeOperation.CHARGER_CONSTANTE:
                # On recupère l'index de la constante
                # on vérifie qu'il existe (index + 1 parce que ça commence à zéro en python)
                # on récupère et on empile la constante

                constantes = self.programme.constantes
                index = instruction.operande

                if index + 1 > len(constantes):
                    raise IndexError("Constante introuvable.")

                self.empiler(constantes[index])

            case CodeOperation.ADDITION:
                # on additionne les nombres et les textes

                droite = self.depiler()
                gauche = self.depiler()

                if isinstance(droite, Nombre) and isinstance(gauche, Nombre):
                    self.empiler(Nombre(gauche.valeur + droite.valeur))
                elif isinstance(droite, Texte) and isinstance(gauche, Texte):
                    self.empiler(Texte(gauche.valeur + droite.valeur))
                else:
                    raise TypeError(
                        f"Types incompatibles pour {instruction.code.name}."
                    )
            case CodeOperation.SOUSTRACTION:
                # on soustrait que des nombres

                droite = self.depiler()
                gauche = self.depiler()

                if isinstance(droite, Nombre) and isinstance(gauche, Nombre):
                    self.empiler(Nombre(gauche.valeur - droite.valeur))
                else:
                    raise TypeError(
                        f"Types incompatibles pour {instruction.code.name}."
                    )
            case CodeOperation.MULTIPLICATION:
                # on multiplie que des nombres

                droite = self.depiler()
                gauche = self.depiler()
                if isinstance(droite, Nombre) and isinstance(gauche, Nombre):
                    self.empiler(Nombre(gauche.valeur * droite.valeur))
                else:
                    raise TypeError(
                        f"Types incompatibles pour {instruction.code.name}."
                    )
            case CodeOperation.DIVISION:
                # on divise que des nombres (attention à ZeroDivisionError)

                droite = self.depiler()
                gauche = self.depiler()

                if isinstance(droite, Nombre) and isinstance(gauche, Nombre):
                    if droite.valeur == 0:
                        raise ZeroDivisionError("Division par zéro.")
                    else:
                        self.empiler(Nombre(gauche.valeur / droite.valeur))
                else:
                    raise TypeError(
                        f"Types incompatibles pour {instruction.code.name}."
                    )

            case CodeOperation.EGAL:
                # On compare n'importe quelles valeurs,
                # on verifie que droite et gauche sont de memes types et ont la meme valeur,
                # on empile que des booleens

                droite = self.depiler()
                gauche = self.depiler()

                if type(gauche) == type(droite):
                    if gauche.valeur == droite.valeur:
                        self.empiler(Booleen(True))
                    elif gauche.valeur != droite.valeur:
                        self.empiler(Booleen(False))
                else:
                    self.empiler(Booleen(False))

            case CodeOperation.NON:
                # On accepte uniquement un booleen
                # Ici, le NON utilise une seule valeur
                # on verifie que la valeur_bool stocké est de type bool
                # on empile son inverse

                valeur_bool = self.depiler()

                if isinstance(valeur_bool, Booleen):
                    if valeur_bool.valeur == False:
                        self.empiler(Booleen(True))
                    elif valeur_bool.valeur == True:
                        self.empiler(Booleen(False))
                else:
                    raise TypeError(
                        f"Types incompatibles pour {instruction.code.name}."
                    )

            case CodeOperation.RETIRER:
                # on depile et verifie que valeur_retiree est placée dans 'dernier_resultat"
                valeur_retiree = self.depiler()
                self.dernier_resultat = valeur_retiree

    def executer(self) -> Valeur:
        # vider la pile
        # remettre `dernier_resultat` à `None`
        # parcourir les instructions et exécuter chacune
        # vérifier qu'un résultat existe et que la pile est vide
        # retourner le dernier résultat.

        self.pile_valeurs.clear()
        self.dernier_resultat = None

        for inst in self.programme.instructions:
            self.executer_instruction(inst)

        if self.dernier_resultat is None or len(self.pile_valeurs) > 0:
            raise ValueError("Programme incomplet.")

        return self.dernier_resultat


def creer_exemple() -> tuple[Programme, Programme, Programme]:
    ### Calcul : `(2 + 3) * 4`
    constantes_1 = [Nombre(2), Nombre(3), Nombre(4)]

    instructions_1 = [
        Instruction(CodeOperation.CHARGER_CONSTANTE, 0),
        Instruction(CodeOperation.CHARGER_CONSTANTE, 1),
        Instruction(CodeOperation.ADDITION),
        Instruction(CodeOperation.CHARGER_CONSTANTE, 2),
        Instruction(CodeOperation.MULTIPLICATION),
        Instruction(CodeOperation.RETIRER),
    ]

    ### Concaténation de texte
    constantes_2 = [Texte("Py"), Texte("thon")]

    instructions_2 = [
        Instruction(CodeOperation.CHARGER_CONSTANTE, 0),
        Instruction(CodeOperation.CHARGER_CONSTANTE, 1),
        Instruction(CodeOperation.ADDITION),
        Instruction(CodeOperation.RETIRER),
    ]

    ### Comparaison et négation
    constantes_3 = [Nombre(2), Nombre(3)]

    instructions_3 = [
        Instruction(CodeOperation.CHARGER_CONSTANTE, 0),
        Instruction(CodeOperation.CHARGER_CONSTANTE, 1),
        Instruction(CodeOperation.EGAL),
        Instruction(CodeOperation.NON),
        Instruction(CodeOperation.RETIRER),
    ]

    return (
        Programme(instructions=instructions_1, constantes=constantes_1),
        Programme(instructions=instructions_2, constantes=constantes_2),
        Programme(instructions=instructions_3, constantes=constantes_3),
    )


if __name__ == "__main__":
    # 1. On crée le programme d'exemple
    programme_1, programme_2, programme_3 = creer_exemple()

    # 2. On donne le programme à la machine
    machine_1 = MachineVirtuelle(programme=programme_1)
    # 3. On exécute
    resultat_1 = machine_1.executer()
    # 4. on affiche le résultat
    print(f"Le résultat du Calcul : (2 + 3) * 4 est : {resultat_1}")

    machine_2 = MachineVirtuelle(programme=programme_2)
    resultat_2 = machine_2.executer()
    print(f"Le résultat de la Concaténation de texte est: {resultat_2}")

    machine_3 = MachineVirtuelle(programme=programme_3)
    resultat_3 = machine_3.executer()
    print(f"Le résultat de la Comparaison et négation est : {resultat_3}")
