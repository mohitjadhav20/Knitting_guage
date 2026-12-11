import tkinter as tk

class KnittingGaugeHelper:
    def __init__(self, root):
        self.root = root
        self.root.title('Knitting Gauge Swatch Helper')
        self.root.geometry('800x600')

        tk.Label(root, text='Stitches in Swatch').grid(row=0, column=0, padx=5, pady=5)
        self.stitches = tk.Entry(root)
        self.stitches.grid(row=0, column=1)

        tk.Label(root, text='Swatch Width').grid(row=1, column=0, padx=5, pady=5)
        self.width = tk.Entry(root)
        self.width.grid(row=1, column=1)

        tk.Label(root, text='Garment Width').grid(row=2, column=0, padx=5, pady=5)
        self.garment = tk.Entry(root)
        self.garment.grid(row=2, column=1)

        tk.Button(root, text='Calculate', command=self.calculate).grid(row=3, column=0, columnspan=2, pady=10)

        self.result = tk.Label(root, text='')
        self.result.grid(row=4, column=0, columnspan=2)

        self.canvas = tk.Canvas(root, width=500, height=300, bg='white')
        self.canvas.grid(row=5, column=0, columnspan=2, pady=10)

    def calculate(self):
        try:
            stitches = float(self.stitches.get())
            width = float(self.width.get())
            garment = float(self.garment.get())

            needed = round((stitches / width) * garment)
            self.result.config(text=f'Required Stitches: {needed}')

            self.canvas.delete('all')
            cols = min(20, max(1, needed))
            size = 20
            for i in range(needed):
                x = (i % cols) * size + 10
                y = (i // cols) * size + 10
                self.canvas.create_rectangle(x, y, x+16, y+16, fill='skyblue')
        except Exception:
            self.result.config(text='Enter valid values')

root = tk.Tk()
KnittingGaugeHelper(root)
root.mainloop()
