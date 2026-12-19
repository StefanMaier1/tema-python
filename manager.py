"""Clasa Manager, derivată din Employee (Problema 1)."""
from employee import Employee  # importăm clasa de bază din fișierul employee.py


def make_department(team_number, surnames):
    """Construiește denumirea departamentului: numărul echipei, apoi numele de familie, separate cu '_'."""
    return f"{team_number}_" + "_".join(surnames)  # ex: make_department(1, ["Maier", "Popescu"]) -> "1_Maier_Popescu"


class Manager(Employee):  # Manager moștenește Employee: primește name, salary, tasks, emp_count etc.
    """Un angajat cu poziție, departament și taskuri primite la creare."""

    mgr_count = 0  # variabilă de CLASĂ: numărul de obiecte Manager existente (comună tuturor instanțelor)

    def __init__(self, name, salary, task, position, department):  # argumentele cerute de temă
        super().__init__(name, salary)  # apelăm constructorul lui Employee: setează name, salary, tasks = {} și crește emp_count
        Manager.mgr_count += 1  # numărăm managerul nou creat (imediat după super(), ca __del__ să rămână corect)
        self.position = position  # poziția managerului, un str (ex: "Dev", "QA", "Team Lead")
        self.department = department  # departamentul, un str de forma "<nr_echipa>_<nume1>_<nume2>..."
        self.tasks.update(task)  # task este un dict {nume_task: status}; îl copiem în dicționarul self.tasks moștenit

    def display_employee(self):  # suprascrie (override) metoda din Employee
        print("Position : ", self.position)  # X % 6 == 4 -> se afișează DOAR poziția

    def __del__(self):  # apelat când obiectul este distrus
        Manager.mgr_count -= 1  # scădem contorul managerilor
        super().__del__()  # apelăm și __del__ din Employee, care scade emp_count
