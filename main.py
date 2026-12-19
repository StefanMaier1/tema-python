"""Problema 1 - crearea și afișarea obiectelor Manager și Employee.  Rulare: python main.py"""
from employee import Employee  # clasa de bază
from manager import Manager, make_department  # clasa derivată și funcția pentru departament

PRENUME = "Stefan-Alexandru"  # toate prenumele, cu cratimă
NUME = "Maier"  # toate numele de familie
X = len(PRENUME)  # X = numărul de litere din prenume, cratima inclusă -> 16 (nefolosit aici, X % 6 = 4 e implementat în Manager)
Y = len(NUME)  # Y = numărul de litere din nume -> 5

NR_MANAGERI = Y // 5  # Y/5 = 1 manager (împărțire întreagă; 5/5 e exact 1)
NR_TASKURI = round(Y / 6)  # Y/6 = 0.83..., rotunjit la 1 task per manager (decizie documentată în README)

ECHIPA = ["Maier", "Creanga"]  # EXEMPLU: înlocuiți cu numele de familie reale ale echipei
DEPARTAMENT = make_department(26, ECHIPA)  # echipa nr. 1 -> "1_Maier_Popescu_Ionescu"
POZITII = ["Dev", "QA", "Support", "Team Lead", "Scrum Master"]  # poziții posibile pentru manageri

manageri = []  # listă în care păstrăm obiectele Manager (altfel ar fi șterse imediat de __del__)
for i in range(NR_MANAGERI):  # creăm Y/5 manageri
    taskuri = {f"task_{i + 1}_{j + 1}": "New" for j in range(NR_TASKURI)}  # dict {nume_task: status} cu Y/6 taskuri
    manageri.append(Manager(f"Manager{i + 1}", 7000 + 500 * i, taskuri, POZITII[i % len(POZITII)], DEPARTAMENT))  # un Manager nou

angajati = [Employee("Alin", 5000), Employee("Bianca", 4500)]  # câteva obiecte Employee (clasa de bază)

print("--- display_employee pentru obiectele Manager ---")  # titlu pentru ieșire
for m in manageri:  # parcurgem toți managerii
    m.display_employee()  # varianta din Manager: doar poziția

print("--- display_employee pentru obiectele Employee ---")  # titlu pentru ieșire
for e in angajati:  # parcurgem angajații obișnuiți
    e.display_employee()  # varianta din Employee: nume și salariu

print("--- Contoare ---")  # titlu pentru ieșire
print("emp_count (instanță Employee):", angajati[0].emp_count)  # emp_count citit printr-o instanță Employee
print("emp_count (instanță Manager):", manageri[0].emp_count)  # același atribut, moștenit; valoare identică (managerii sunt și angajați)
print("mgr_count:", Manager.mgr_count)  # numărul de manageri
print("Taskuri primul manager:", manageri[0].tasks)  # verificare: Y/6 taskuri
print("Departament:", manageri[0].department)  # verificare: formatul departamentului
