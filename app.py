"""Standard-library desktop interface. Run with python app.py."""
import tkinter as tk
from tkinter import ttk
from fractions import Fraction
from dice import parse_notation, distribution, expected_value, target_probability, roll


def calculate(notation, target, comparison):
    args = parse_notation(notation)
    try:
        if type(target) not in (int, str):
            raise ValueError
        target = int(target)
    except (ValueError, TypeError):
        raise ValueError('Target must be an integer.') from None
    n, s, m = args
    outcomes = distribution(*args)
    return outcomes, expected_value(*args), target_probability(n, s, target, m, comparison)


class DiceApp(ttk.Frame):
    def __init__(self, root):
        super().__init__(root, padding=16)
        self.pack(fill='both', expand=True)
        root.title('Dice Probability Calculator — v1.0.0')
        root.geometry('760x560')
        root.minsize(480, 420)
        self.notation = tk.StringVar(value='2d6')
        self.target = tk.StringVar(value='7')
        self.comparison = tk.StringVar(value='>=')
        self.result = tk.StringVar()
        self.roll_result = tk.StringVar()
        self.error = tk.StringVar()
        self.outcomes = {}
        controls = ttk.Frame(self)
        controls.pack(fill='x')
        for label, var, width in [('Dice notation', self.notation, 18), ('Target', self.target, 10)]:
            group = ttk.Frame(controls)
            group.pack(side='left', padx=(0, 12))
            ttk.Label(group, text=label).pack(anchor='w')
            ttk.Entry(group, textvariable=var, width=width).pack()
        group = ttk.Frame(controls)
        group.pack(side='left')
        ttk.Label(group, text='Comparison').pack(anchor='w')
        ttk.Combobox(group, textvariable=self.comparison, values=('>=','>','<=','<','==','!='), state='readonly', width=6).pack()
        buttons = ttk.Frame(self)
        buttons.pack(fill='x', pady=12)
        ttk.Button(buttons, text='Calculate', command=self.refresh).pack(side='left')
        ttk.Button(buttons, text='Roll dice', command=self.do_roll).pack(side='left', padx=8)
        ttk.Label(self, textvariable=self.error, foreground='#b00020', wraplength=440).pack(anchor='w')
        ttk.Label(self, textvariable=self.result, wraplength=440).pack(anchor='w', pady=4)
        ttk.Label(self, textvariable=self.roll_result, wraplength=440).pack(anchor='w')
        ttk.Label(self, text='Outcome distribution (grouped for large ranges)').pack(anchor='w', pady=(12,0))
        self.canvas = tk.Canvas(self, background='white', highlightthickness=1, highlightbackground='#aaaaaa')
        self.canvas.pack(fill='both', expand=True)
        self.canvas.bind('<Configure>', lambda event: self.draw())
        root.bind('<Return>', lambda event: self.refresh())
        self.refresh()

    def refresh(self):
        self.error.set('')
        self.roll_result.set('')
        try:
            self.outcomes, mean, p = calculate(self.notation.get(), self.target.get(), self.comparison.get())
            exact = str(p) if len(str(p)) <= 100 else '(exact fraction too long to display)'
            self.result.set(f'Probability: {float(p):.6%}  |  Exact: {exact}\nMean: {mean}  |  Range: {min(self.outcomes)} to {max(self.outcomes)}')
        except ValueError as exc:
            self.error.set(str(exc))
            self.outcomes = {}
            self.result.set('')
        self.draw()

    def do_roll(self):
        self.error.set('')
        try:
            notation = self.notation.get()
            self.roll_result.set(f'{notation}: rolled {roll(*parse_notation(notation))}')
        except ValueError as exc:
            self.roll_result.set('')
            self.error.set(str(exc))

    def draw(self):
        c = self.canvas
        c.delete('all')
        if not self.outcomes:
            return
        w, h = c.winfo_width(), c.winfo_height()
        if w < 100 or h < 80:
            return
        values = list(self.outcomes.values())
        step = max(1, (len(values)+79)//80)
        bins = [sum(values[i:i+step]) for i in range(0,len(values),step)]
        peak, total = max(bins), sum(bins)
        left, bottom = 48, h-30
        span = (w-left-12)/len(bins)
        c.create_text(4, 12, anchor='nw', text=f'{float(Fraction(peak,total)):.2%}', fill='#333333')
        c.create_line(left,bottom,w-12,bottom,fill='#555555')
        for i, value in enumerate(bins):
            x = left+i*span
            c.create_rectangle(x,bottom-(h-55)*float(Fraction(value,peak)),x+max(1,span-1),bottom,fill='#34699a',outline='')
        c.create_text(left,bottom+12,anchor='w',text=str(min(self.outcomes))[:24])
        c.create_text(w-12,bottom+12,anchor='e',text=str(max(self.outcomes))[:24])


if __name__ == '__main__':
    root = tk.Tk()
    DiceApp(root)
    root.mainloop()
