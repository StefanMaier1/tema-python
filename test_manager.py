"""Teste pytest pentru Problema 1 (bonus).  Rulare: pytest  (din folderul problema1)"""
from employee import Employee  # clasa de bază
from manager import Manager, make_department  # clasa testată și funcția pentru departament


def test_make_department():  # departamentul = numărul echipei + numele separate cu '_'
    assert make_department(3, ["Maier", "Popescu"]) == "3_Maier_Popescu"  # verificăm formatul exact


def test_mgr_count_creste_si_scade():  # contorul de manageri trebuie să urmeze obiectele create/șterse
    inainte = Manager.mgr_count  # valoarea inițială (testele pot rula în orice ordine)
    m = Manager("Ana", 7000, {"t1": "New"}, "QA", "1_Maier")  # creăm un manager
    assert Manager.mgr_count == inainte + 1  # contorul a crescut cu 1
    del m  # distrugem obiectul -> se apelează __del__
    assert Manager.mgr_count == inainte  # contorul a revenit


def test_manager_creste_si_emp_count():  # un Manager este și Employee, deci crește și emp_count
    inainte = Employee.emp_count  # valoarea inițială
    m = Manager("Ion", 7000, {}, "Dev", "1_Maier")  # creăm un manager
    assert m.emp_count == inainte + 1  # emp_count moștenit a crescut
    assert Employee.emp_count == m.emp_count  # același atribut de clasă, văzut din ambele clase
    del m  # curățăm


def test_taskurile_se_pastreaza():  # dicționarul de taskuri ajunge în self.tasks
    m = Manager("Ana", 7000, {"t1": "New", "t2": "Blocked"}, "QA", "1_Maier")  # manager cu 2 taskuri
    assert m.tasks == {"t1": "New", "t2": "Blocked"}  # taskurile sunt cele date


def test_display_employee_afiseaza_doar_pozitia(capsys):  # X % 6 == 4 -> doar poziția
    m = Manager("Ana", 7000, {"t1": "New"}, "Scrum Master", "1_Maier")  # manager de test
    m.display_employee()  # afișăm
    iesire = capsys.readouterr().out  # ce s-a scris pe ecran
    assert "Scrum Master" in iesire  # poziția apare
    assert "Ana" not in iesire and "7000" not in iesire and "1_Maier" not in iesire  # nimic altceva nu apare


def test_employee_display_ramane_neschimbat(capsys):  # clasa de bază nu e afectată de override
    Employee("Alin", 5000).display_employee()  # afișăm un angajat obișnuit
    assert "Alin" in capsys.readouterr().out  # numele apare în continuare
