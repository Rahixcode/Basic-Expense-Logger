from datetime import date
import csv
from rich.console import Console
from rich.table import Table


console = Console()

def main() -> None:

    table = Table(title="Basic Expense Logger")

    table.add_column("Context", justify="left", style="cyan", no_wrap=True)
    table.add_column("Command", style="magenta")

    table.add_row("Log a new expense", "1")
    table.add_row("View expenses", "2")
    table.add_row("View total spent", "3")
    table.add_row("Exit", "4")

    console.print(table)

    while True:
        console.print("[bold medium_purple1]Command: [/bold medium_purple1]", end="")
        cmd: str = input("")
        try:
            if cmd == '1':
                console.print("[pale_turquoise1]Type 'done' to stop adding[/pale_turquoise1]")
                while True:
                    try:
                        console.print("[orchid]Expense ammount: [/orchid]", end="")
                        expn = input("")
                        if expn == 'done':
                            console.print(f"[green]..Done[/green]")
                            break
                        console.print("[orchid]Description: [/orchid]", end="")
                        reason: str = str(input(""))
                        time = date.today()
                        console.print(f"[green]{log_new_expn(expn, reason, time)}[/green]")
                    except ValueError:
                        pass

            if cmd == '2':
                console.print(view_expenses("expense.csv"))
            if cmd == '3':
                console.print(f"[bold chartreuse3]Total spent: [/bold chartreuse3][cyan]${view_total_spent('expense.csv')}0[/cyan]", sep="")
            if cmd == '4':
                console.print("[bold red]Program Stoped[/bold red]")
                break
            else:
                raise ValueError
        except ValueError:
            pass



def log_new_expn(expn, reason, time):
    try:
        if type(expn) == str:
            float(expn)
    except ValueError:
        console.print("[bold red]Amount is not and number[/bold red]")
        console.print("[green]..Retry[/green]")
        raise ValueError

    with open("expense.csv", "a") as file:
        write = csv.DictWriter(file, fieldnames=["date", "amount", "description"])
        write.writerow({"date": time, "amount": expn, "description": reason})
        return "..Saved"



def view_expenses(file):
    with open(file, "r") as out:
        output = csv.DictReader(out)

        tble = Table(title="Past Expenses")

        tble.add_column("Date", justify="left", style="cyan")
        tble.add_column("Amount", style="magenta")
        tble.add_column("Description", justify="left", style="green")

        for row in output:
            tble.add_row(row['date'], row['amount'], row['description'])

        return tble



def view_total_spent(file):
    spent: float = 0.0

    with open(file, "r") as rd:
        reader = csv.DictReader(rd)

        for row in reader:
            ammount = float(row['amount'])
            spent += ammount

        return spent


if __name__ == "__main__":
    main()
