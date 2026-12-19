cd# Tema de parcurs – Maier Ștefan-Alexandru

## 1. Prerequisites & run

**Cerințe:** Python 3.8+ (testat cu 3.12) și pachetele din `requirements.txt` (`pandas`, `matplotlib`, `pytest`).

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m idlelib   # optional pentru IDLE
```

**Structura folderului**

```
maier.stefan-alexandru
├── README.md
├── requirements.txt
├── problema1
│   ├── employee.py       # clasa dată, cu 2 modificări minime
│   ├── manager.py        # clasa Manager + funcția make_department
│   ├── main.py           # programul care creează și afișează obiectele
│   └── test_manager.py   # teste pytest (bonus)
└── problema2
    ├── data.csv          # exportat din data.xlsx (foaia "in")
    └── plot_data.py      # citire cu pandas + grafice cu matplotlib
```

**Rulare**

| Ce | Comandă (din folderul respectiv) |
|---|---|
| Problema 1 | `python main.py` |
| Teste Problema 1 | `pytest` |
| Problema 2 | `python plot_data.py` (se deschid 3 ferestre cu grafice) |

`data.csv` trebuie să rămână în același folder cu `plot_data.py` (se caută relativ la script, deci scriptul poate fi rulat de oriunde).

## 2. Explicație

### Calculul lui X și Y
- Prenume: `Stefan-Alexandru` → 6 + 1 (cratima) + 9 = **X = 16**, deci **X % 6 = 4**.
- Nume: `Maier` → **Y = 5**.
- Ambele se calculează în cod cu `len(...)` (`problema1/main.py` liniile 7–8, `problema2/plot_data.py` liniile 9–10).

### Problema 1
Fișiere: `employee.py`, `manager.py`, `main.py`, `test_manager.py`.

**Modificări în `employee.py`** (marcate cu `# MODIFICAT`):
1. `empCount` → `emp_count`. Cerința cere atributul `emp_count`, iar metoda `display_emp_count` din fișierul original îl folosea deja (cu numele vechi ar fi dat `AttributeError`).
2. `emp1 = Employee(...)` a fost mutat sub `if __name__ == "__main__":`, altfel se crea un angajat la fiecare `import` și contoarele ieșeau cu 1 în plus.

**`manager.py`**
- Linia 10: `class Manager(Employee)` – moștenire; `Manager` primește `name`, `salary`, `tasks`, `emp_count`.
- Linia 13: `mgr_count = 0` – variabilă de **clasă** (`int`), comună tuturor instanțelor; se modifică prin `Manager.mgr_count`.
- Linia 15: constructorul cu argumentele cerute: `name, salary, task, position, department`.
- Linia 16: `super().__init__(name, salary)` – apelează constructorul din `Employee` (setează `name`, `salary`, `tasks = {}` și crește `emp_count`).
- Linia 17: `Manager.mgr_count += 1` – numără managerul.
- Liniile 18–19: `position` și `department` sunt `str`.
- Linia 20: `task` este un `dict` `{nume_task: status}`, copiat în `self.tasks` cu `update`.
- Liniile 22–23: `display_employee` suprascrie metoda din `Employee` (override). Pentru X % 6 == 4 afișează **doar poziția**.
- Liniile 25–27: `__del__` scade `mgr_count` și apelează `super().__del__()` ca să scadă și `emp_count`.
- Liniile 5–7: `make_department(team_number, surnames)` construiește departamentul: numărul echipei + numele de familie separate cu `_`, de exemplu `1_Maier_Popescu_Ionescu`.

**`main.py`**
- Linia 10: `NR_MANAGERI = Y // 5` → 1 manager.
- Linia 11: `NR_TASKURI = round(Y / 6)` → `5/6 ≈ 0.83`, rotunjit la **1 task** per manager.
- Linia 13: `ECHIPA` conține numele de familie ale echipei (în fișier sunt exemple, înlocuiți-le cu cele reale).
- Liniile 18–20: bucla creează managerii; fiecare primește un dicționar cu `NR_TASKURI` taskuri cu statusul `"New"`.
- Linia 22: două obiecte `Employee` obișnuite.
- Apoi se apelează `display_employee` pe toți managerii (afișează doar poziția) și pe toți angajații (nume + salariu).
- Se afișează `emp_count` printr-o instanță `Employee` și printr-una `Manager`. **Valoarea e aceeași (3)**, deoarece `Manager` nu redefinește `emp_count`, ci îl moștenește: este tot `Employee.emp_count`, iar un manager este și angajat.

**Ieșirea programului**
```
--- display_employee pentru obiectele Manager ---
Position :  Dev
--- display_employee pentru obiectele Employee ---
Name :  Alin , Salary:  5000
Name :  Bianca , Salary:  4500
--- Contoare ---
emp_count (instanță Employee): 3
emp_count (instanță Manager): 3
mgr_count: 1
Taskuri primul manager: {'task_1_1': 'New'}
Departament: 26_Maier_Creanga
```

**Teste (bonus)** – `test_manager.py`, 6 teste: formatul departamentului, `mgr_count` crește/scade, `emp_count` crește la crearea unui manager, taskurile se păstrează, `display_employee` afișează doar poziția, `Employee.display_employee` rămâne neschimbat.

### Problema 2
- `data.xlsx` (foaia `in`, 169 rânduri, coloanele `Durata, Puls, MaxPuls, Calorii`) a fost exportat în `data.csv` cu `pd.read_excel(..., sheet_name="in").to_csv("data.csv", index=False)`.
- **Valori lipsă:** coloana `Calorii` are 5 celule goale (rândurile 17, 27, 91, 118, 141). Sunt sărite cu `dropna()` pe fiecare coloană (linia 30), deci celelalte coloane își păstrează toate valorile.
- Linia 23: `df = pd.read_csv(...)` → `DataFrame` (tip `pandas.DataFrame`).
- Liniile 13–21: tabelul din temă ca dicționar `X % 6 → (culoare Durata, culoare Puls, marker)`; pentru 16 % 6 = 4 rezultă **oranj, albastru, punct (`.`)**. Am interpretat ordinea ca prima culoare = `Durata`, a doua = `Puls`.
- Liniile 26–38: funcția `traseaza` desenează o linie pentru fiecare coloană cerută (x = indexul rândului, y = valoarea).
- Linia 41: toate valorile, toate cele 4 coloane.
- Linia 42: `df.head(X)` → primele 16 rânduri, coloanele `Durata, Puls, Calorii`.
- Liniile 43–48: `df.tail(Y)` → ultimele 5 rânduri, doar `Durata` și `Puls`, cu culorile și markerul din tabel.
- Linia 49: `plt.show()` afișează cele 3 figuri.

### Decizii luate
- `Y/6 = 0.83…` → rotunjit la 1 task (`round`); cu `//` ar fi ieșit 0 taskuri.
- Parametrul `task` din constructorul `Manager` este un `dict` `{nume_task: status}`, același format ca `Employee.tasks`.
- Valorile lipsă din `Calorii` sunt ignorate, nu completate.

## 3. Referințe bibliografice
- Tema și materialele din curs (`calp.python.extras`, documentația profesorului).
- https://www.w3schools.com/python/pandas/default.asp
- https://www.w3schools.com/python/matplotlib_intro.asp
- https://www.tutorialspoint.com/pytest/index.htm
- https://code.visualstudio.com/docs/python/testing
- Link conversație AI:(https://claude.ai/share/803baa99-feba-440a-b43a-18114df0aab4)

