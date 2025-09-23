"""Détermine si une chaîne de caractères est un palindrome."""

#### Fonction secondaire

def ispalindrome(p):
    """Renvoie True si la chaîne de caractères en entrée est un palindrome."""
    p = p.lower()
    p = p.replace("é", "e")
    p = p.replace("è", "e")
    p = p.replace("ê", "e")
    p = p.replace("ë", "e")
    p = p.replace("à", "a")
    p = p.replace("â", "a")
    p = p.replace("ä", "a")
    p = p.replace("î", "i")
    p = p.replace("ï", "i")
    p = p.replace("ô", "o")
    p = p.replace("ö", "o")
    p = p.replace("ù", "u")
    p = p.replace("û", "u")
    p = p.replace("ü", "u")
    p = p.replace("ç", "c")
    p = p.replace(" ", "")
    p = p.replace(",", "")
    p = p.replace(":", "")
    p = p.replace(";", "")
    p = p.replace("!", "")
    p = p.replace("?", "")
    p = p.replace("-", "")
    p = p.replace("'", "")
    return p == p[::-1]

#### Fonction principale


def main():
    """Fonction principale qui fait appel a ispalinfrome"""
    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
