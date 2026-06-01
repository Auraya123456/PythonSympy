import sympy as sp

# 1.
# Vytvoření symbolů m (hmotnost) a v (rychlost)
m, v = sp.symbols('m v')
# Zápis vzorce pro kinetickou energii
E_k = sp.Rational(1, 2) * m * v**2
# Zobrazení výrazu
print(f"Kinetická energie: {E_k}")

# 2.
# Dosazení hodnot pomocí metody .subs()
vyraz_s_hodnotami = E_k.subs({m: 1200, v: 25})
# Výpočet číselné hodnoty
print("Přesná hodnota:", vyraz_s_hodnotami)
# Použití .evalf() pro numerický výsledek
numericky_vysledek = vyraz_s_hodnotami.evalf()
print("Numerický výsledek:", numericky_vysledek)

# 3.
# Definice symbolů A a B
A, B = sp.symbols('A B')
# Zápis výrazu v SymPy
vyraz = (A + B)**2 - (A**2 + 2*A*B)
# Použití expand() pro roznásobení závorek
roznasobeno = sp.expand(vyraz)
print("Po roznásobení:", roznasobeno)
# Použití simplify() pro zjednodušení
zjednoduseno = sp.simplify(vyraz)
print("Po zjednodušení:", zjednoduseno)

# 4.
# Definice symbolu x
x = sp.symbols('x')
# Zápis výrazu
vyraz = x**2 - 25
# Použití factor() pro rozklad na součin
rozklad = sp.factor(vyraz)
print("Rozklad na součin:", rozklad)

# 5.
s, v, t = sp.symbols('s v t')
rovnice = sp.Eq(s, v * t)
# vyjádříme čas 't'
vyjadrene_t = sp.solve(rovnice, t)[0]
# Dosazení hodnot s = 150 km, v = 75 km/h
vysledek_t = vyjadrene_t.subs({s: 150, v: 75})
# Výpis výsledného času
print(f"Výsledný čas je: {vysledek_t} h")

# 6.
# Definice symbolu t (čas)
t = sp.symbols('t')
# Zápis rovnice pro výšku h
h = -5*t**2 + 20*t
# Najdi čas, kdy je výška h = 0
casy_dopadu = sp.solve(sp.Eq(h, 0), t)
print("Časy, kdy je míč na zemi (h=0):", casy_dopadu)

# 7.
s, t = sp.symbols('s t')
# Zápis soustavy rovnic
rovnice1 = sp.Eq(3*s + 2*t, 44)
rovnice2 = sp.Eq(2*s + 5*t, 46)
# Použití solve() pro soustavu rovnic
reseni = sp.solve([rovnice1, rovnice2], (s, t))
print("Výsledek:", reseni)

# 8.
# Definice symbolů a zápis rovnice
U, R, I = sp.symbols('U R I')
ohm_zakon = sp.Eq(U, R * I)
# Vyjádření odporu R a proudu I
vyjadrene_R = sp.solve(ohm_zakon, R)[0]
vyjadrene_I = sp.solve(ohm_zakon, I)[0]
# Výpis výsledků
print(f"Odpor R = {vyjadrene_R}")
print(f"Proud I = {vyjadrene_I}")

# 9.
# Definice symbolů
rho, m, V = sp.symbols('rho m V')
# Zápis vzorce pro hustotu
vzorec_hustota = sp.Eq(rho, m / V)
# Vyjádření hmotnosti 'm' pomocí solve()
vyjadrene_m = sp.solve(vzorec_hustota, m)[0]
print(f"Vyjádřená hmotnost m = {vyjadrene_m}")
# Dosazení hodnot rho = 7800, V = 0.002
dosazene_hodnoty = vyjadrene_m.subs({rho: 7800, V: 0.002})
# Výpočet hmotnosti pomocí .evalf()
vysledna_hmotnost = dosazene_hodnoty.evalf()
print(f"Výsledná hmotnost je: {vysledna_hmotnost} kg")

# 10.
# Definice symbolů p a q
p, q = sp.symbols('p q')
# Zápis výrazu v SymPy
vyraz = (p + q)**3
# Použití expand() pro roznásobení
roznasobeny_vyraz = sp.expand(vyraz)
print("Roznásobený výraz:")
print(roznasobeny_vyraz)

# 11.
# Definice symbolů a a b
a, b = sp.symbols('a b')
# Zápis obou výrazů
vyraz1 = (a + b)**2
vyraz2 = a**2 + 2*a*b + b**2
# Odečtení obou výrazů a zjednodušení výsledku pomocí simplify()
rozdil = vyraz1 - vyraz2
vysledek = sp.simplify(rozdil)
print("Výsledek po odečtení a zjednodušení:", vysledek)

# 12.
# Definice symbolů v, s, t
v, s, t = sp.symbols('v s t')
# Zápis rovnice pomocí Eq()
rovnice_rychlost = sp.Eq(v, s / t)
# Pomocí solve() vyjádříme dráhu (s) a čas (t)
vyjadrene_s = sp.solve(rovnice_rychlost, s)[0]
vyjadrene_t = sp.solve(rovnice_rychlost, t)[0]
# Výpis výsledků
print(f"Vyjádřená dráha s = {vyjadrene_s}") 
print(f"Vyjádřený čas   t = {vyjadrene_t}")

# 13.
# Definice symbolu x
x = sp.symbols('x')
# Definice rovnice 3x + 7 = 25
rovnice = sp.Eq(3*x + 7, 25)
# Hledání řešení rovnice pomocí solve()
reseni_x = sp.solve(rovnice, x)[0]
print(f"Řešení rovnice x = {reseni_x}")
# Dosazení výsledku zpět do původní rovnice pomocí subs()
zkouska = rovnice.subs({x: reseni_x})
print(f"Vyšla zkouška: {zkouska}")

# 14.
# Definice symbolů p, q, d, C
p, q, d, C = sp.symbols('p q d C')
# Zápis rovnice pomocí Eq()
rovnice_cena = sp.Eq(C, p * q + d)
# Vyjádření počtu kusů 'q' pomocí solve()
vyjadrene_q = sp.solve(rovnice_cena, q)[0]
print(f"Vyjádřený počet kusů q = {vyjadrene_q}")  # Výstup: (C - d)/p
# Dosazení hodnot: C = 550, p = 45, d = 100
dosazene_hodnoty = vyjadrene_q.subs({C: 550, p: 45, d: 100})
# Výpočet počtu kusů
pocet_kusu = dosazene_hodnoty.evalf()
print(f"Výsledný počet kusů: {pocet_kusu}")
