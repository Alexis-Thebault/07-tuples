import sys
sys.setrecursionlimit(2000)


def artcode_i(s):
    """retourne la liste de tuples selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    c = list(s)
    l = []
    oc = 1
    for j in range(len(c)):
        if j == 0:
            continue
        if c[j] == c[j-1]:
            oc += 1
        if c[j] != c[j-1] or j == len(c)-1:
            l.append((c[j-1],oc))
            oc = 1
        if j == len(c)-1 and c[j] != c[j-1]:
            l.append((c[j],1))
    return l

def artcode_r(s):
    """retourne la liste de tuples selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:
        return []
    c = s[0]
    count = 1
    while count < len(s) and s[count] == c:
        count += 1

    return [(c, count)] + artcode_r(s[count:])

def main():
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
