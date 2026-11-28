import tkinter as tk
from tkinter import ttk, messagebox


class AVLNode:
    def __init__(self, employee_id, name, department):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.left = self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None
        self.last_rotation = "None"

    @staticmethod
    def height(node):
        return node.height if node else 0

    def balance_factor(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def rotate_right(self, z):
        y, t2 = z.left, z.left.right
        y.right, z.left = z, t2
        self.update_height(z)
        self.update_height(y)
        return y

    def rotate_left(self, z):
        y, t2 = z.right, z.right.left
        y.left, z.right = z, t2
        self.update_height(z)
        self.update_height(y)
        return y

    def rebalance(self, node, operation):
        self.update_height(node)
        bf = self.balance_factor(node)
        if bf > 1:
            if self.balance_factor(node.left) >= 0:
                self.last_rotation = f"{operation}: LL — Right Rotation"
                return self.rotate_right(node)
            self.last_rotation = f"{operation}: LR — Left + Right Rotation"
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if bf < -1:
            if self.balance_factor(node.right) <= 0:
                self.last_rotation = f"{operation}: RR — Left Rotation"
                return self.rotate_left(node)
            self.last_rotation = f"{operation}: RL — Right + Left Rotation"
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        return node

    def insert(self, employee_id, name, department):
        self.last_rotation = "None"
        if self.search(employee_id):
            return False

        def add(node):
            if node is None:
                return AVLNode(employee_id, name, department)
            if employee_id < node.employee_id:
                node.left = add(node.left)
            else:
                node.right = add(node.right)
            return self.rebalance(node, "Insertion")

        self.root = add(self.root)
        return True

    def search(self, employee_id):
        node = self.root
        while node:
            if employee_id == node.employee_id:
                return node
            node = node.left if employee_id < node.employee_id else node.right
        return None

    @staticmethod
    def minimum_node(node):
        while node and node.left:
            node = node.left
        return node

    def delete(self, employee_id):
        self.last_rotation = "None"
        if not self.search(employee_id):
            return False

        def remove(node, key):
            if node is None:
                return None
            if key < node.employee_id:
                node.left = remove(node.left, key)
            elif key > node.employee_id:
                node.right = remove(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                successor = self.minimum_node(node.right)
                node.employee_id = successor.employee_id
                node.name = successor.name
                node.department = successor.department
                node.right = remove(node.right, successor.employee_id)
            return self.rebalance(node, "Deletion")

        self.root = remove(self.root, employee_id)
        return True

    def inorder(self):
        result = []
        def walk(node):
            if node:
                walk(node.left)
                result.append(node)
                walk(node.right)
        walk(self.root)
        return result

    def minimum(self):
        return self.minimum_node(self.root)

    def maximum(self):
        node = self.root
        if node:
            while node.right:
                node = node.right
        return node

    def clear(self):
        self.root = None
        self.last_rotation = "None"


class AVLEmployeeApp:
    BG, CARD, NAVY = "#f2f5fa", "#ffffff", "#17324d"
    BLUE, GREEN, RED = "#2563eb", "#16845b", "#c0392b"
    MUTED, TEXT = "#64748b", "#1f2937"

    def __init__(self, root):
        self.root = root
        self.root.title("AVL Tree | Employee Record Management")
        self.root.geometry("1200x780")
        self.root.minsize(950, 650)
        self.root.configure(bg=self.BG)
        self.tree = AVLTree()
        self.selected_id = None
        self.build_ui()
        self.refresh()

    def build_ui(self):
        header = tk.Frame(self.root, bg=self.NAVY, padx=20, pady=14)
        header.pack(fill="x")
        tk.Label(header, text="AVL TREE", bg=self.NAVY, fg="white",
                 font=("Arial", 21, "bold")).pack(anchor="w")
        tk.Label(header, text="Employee Record Management System",
                 bg=self.NAVY, fg="#dbeafe", font=("Arial", 11)).pack(anchor="w")

        stats = tk.Frame(self.root, bg=self.BG, padx=14, pady=10)
        stats.pack(fill="x")
        self.stats = {k: tk.StringVar(value="0") for k in
                      ("Employees", "Tree height", "Minimum ID", "Maximum ID")}
        for label, var in self.stats.items():
            card = tk.Frame(stats, bg=self.CARD, padx=12, pady=8,
                            highlightbackground="#dce4ef", highlightthickness=1)
            card.pack(side="left", expand=True, fill="x", padx=(0, 8))
            tk.Label(card, text=label, bg=self.CARD, fg=self.MUTED,
                     font=("Arial", 9)).pack(anchor="w")
            tk.Label(card, textvariable=var, bg=self.CARD, fg=self.NAVY,
                     font=("Arial", 17, "bold")).pack(anchor="w")

        body = tk.Frame(self.root, bg=self.BG, padx=14, pady=0)
        body.pack(fill="both", expand=True, pady=(0, 12))
        left = tk.Frame(body, bg=self.CARD, width=265, padx=13, pady=13,
                        highlightbackground="#dce4ef", highlightthickness=1)
        left.pack(side="left", fill="y", padx=(0, 10))
        left.pack_propagate(False)
        tk.Label(left, text="EMPLOYEE OPERATIONS", bg=self.CARD, fg=self.NAVY,
                 font=("Arial", 10, "bold")).pack(anchor="w", pady=(0, 10))

        self.id_var, self.name_var, self.dept_var = tk.StringVar(), tk.StringVar(), tk.StringVar()
        for label, var in (("Employee ID (integer)", self.id_var),
                           ("Employee name", self.name_var),
                           ("Department", self.dept_var)):
            tk.Label(left, text=label, bg=self.CARD, fg=self.TEXT,
                     font=("Arial", 9, "bold")).pack(anchor="w", pady=(6, 3))
            ttk.Entry(left, textvariable=var).pack(fill="x", ipady=4)

        ttk.Button(left, text="Insert Employee", command=self.insert).pack(fill="x", pady=(12, 4))
        ttk.Button(left, text="Search Employee", command=self.search).pack(fill="x", pady=4)
        ttk.Button(left, text="Delete Employee", command=self.delete).pack(fill="x", pady=4)
        ttk.Button(left, text="Clear Input", command=self.clear_inputs).pack(fill="x", pady=4)
        ttk.Separator(left).pack(fill="x", pady=10)
        tk.Label(left, text="ROTATION DEMOS", bg=self.CARD, fg=self.NAVY,
                 font=("Arial", 10, "bold")).pack(anchor="w")
        tk.Label(left, text="Each test replaces the current tree.",
                 bg=self.CARD, fg=self.MUTED, font=("Arial", 8)).pack(anchor="w", pady=4)
        row = tk.Frame(left, bg=self.CARD)
        row.pack(fill="x")
        for case in ("LL", "RR", "LR", "RL"):
            ttk.Button(row, text=case, command=lambda c=case: self.rotation_demo(c)).pack(
                side="left", expand=True, fill="x", padx=2)
        ttk.Separator(left).pack(fill="x", pady=10)
        ttk.Button(left, text="Sequential Demo (1010–1070)",
                   command=self.sequential_demo).pack(fill="x", pady=4)
        ttk.Button(left, text="Reset Entire Tree", command=self.reset).pack(fill="x", pady=4)

        right = tk.Frame(body, bg=self.BG)
        right.pack(side="left", fill="both", expand=True)
        visual = tk.Frame(right, bg=self.CARD, padx=10, pady=10,
                          highlightbackground="#dce4ef", highlightthickness=1)
        visual.pack(fill="both", expand=True)
        tk.Label(visual, text="TREE VISUALIZATION  |  ID · HEIGHT · BALANCE FACTOR",
                 bg=self.CARD, fg=self.NAVY, font=("Arial", 10, "bold")).pack(anchor="w")
        area = tk.Frame(visual, bg="white")
        area.pack(fill="both", expand=True, pady=(8, 0))
        self.canvas = tk.Canvas(area, bg="white", highlightthickness=0)
        xs = ttk.Scrollbar(area, orient="horizontal", command=self.canvas.xview)
        ys = ttk.Scrollbar(area, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(xscrollcommand=xs.set, yscrollcommand=ys.set)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        ys.grid(row=0, column=1, sticky="ns")
        xs.grid(row=1, column=0, sticky="ew")
        area.rowconfigure(0, weight=1)
        area.columnconfigure(0, weight=1)

        self.status = tk.StringVar(value="Ready. Add an employee to begin.")
        self.rotation = tk.StringVar(value="Last rotation: None")
        statusbox = tk.Frame(right, bg=self.CARD, padx=10, pady=8)
        statusbox.pack(fill="x", pady=(8, 0))
        tk.Label(statusbox, textvariable=self.status, bg=self.CARD, fg=self.TEXT,
                 anchor="w").pack(fill="x")
        tk.Label(statusbox, textvariable=self.rotation, bg=self.CARD, fg=self.BLUE,
                 anchor="w", font=("Arial", 9, "bold")).pack(fill="x", pady=(3, 0))

        bottom = tk.Frame(self.root, bg=self.BG, padx=14, pady=0)
        bottom.pack(fill="x", pady=(0, 12))
        panel = tk.Frame(bottom, bg=self.CARD, padx=10, pady=8,
                         highlightbackground="#dce4ef", highlightthickness=1)
        panel.pack(fill="x")
        tk.Label(panel, text="EMPLOYEE RECORDS & BALANCE FACTORS",
                 bg=self.CARD, fg=self.NAVY, font=("Arial", 10, "bold")).pack(anchor="w")
        cols = ("id", "name", "department", "height", "bf")
        self.table = ttk.Treeview(panel, columns=cols, show="headings", height=4)
        for col, title, width in (
            ("id", "Employee ID", 110), ("name", "Name", 210),
            ("department", "Department", 170), ("height", "Height", 90),
            ("bf", "Balance Factor", 110)):
            self.table.heading(col, text=title)
            self.table.column(col, width=width, anchor="center")
        self.table.pack(fill="x", pady=(6, 0))
        self.inorder_text = tk.StringVar(value="Inorder traversal: —")
        tk.Label(panel, textvariable=self.inorder_text, bg=self.CARD,
                 fg=self.MUTED, anchor="w").pack(fill="x", pady=(6, 0))

    def read_id(self):
        raw = self.id_var.get().strip()
        try:
            if not raw:
                raise ValueError
            return int(raw)
        except ValueError:
            messagebox.showerror("Invalid ID", "Enter an employee ID as a whole number.")
            return None

    def insert(self):
        key = self.read_id()
        if key is None:
            return
        name, dept = self.name_var.get().strip(), self.dept_var.get().strip()
        if not name or not dept:
            messagebox.showwarning("Missing details", "Enter employee name and department.")
            return
        if not self.tree.insert(key, name, dept):
            messagebox.showerror("Duplicate ID", f"Employee ID {key} already exists.")
            return
        self.selected_id = key
        self.status.set(f"Employee {key} inserted successfully.")
        self.finish_operation()

    def search(self):
        key = self.read_id()
        if key is None:
            return
        node = self.tree.search(key)
        if node:
            self.selected_id = key
            self.name_var.set(node.name)
            self.dept_var.set(node.department)
            self.status.set(f"Found {node.name} in {node.department} (ID {key}).")
        else:
            self.selected_id = None
            self.status.set(f"Employee ID {key} was not found.")
        self.tree.last_rotation = "None"
        self.finish_operation()

    def delete(self):
        key = self.read_id()
        if key is None:
            return
        if not self.tree.delete(key):
            messagebox.showinfo("Not found", f"Employee ID {key} does not exist.")
            return
        self.selected_id = None
        self.status.set(f"Employee ID {key} deleted successfully.")
        self.finish_operation()

    def clear_inputs(self):
        self.id_var.set("")
        self.name_var.set("")
        self.dept_var.set("")
        self.status.set("Input fields cleared.")

    def reset(self):
        if self.tree.root and not messagebox.askyesno("Confirm", "Delete all employee records?"):
            return
        self.tree.clear()
        self.selected_id = None
        self.clear_inputs()
        self.status.set("AVL tree reset.")
        self.finish_operation()

    def rotation_demo(self, case):
        cases = {"LL": [30, 20, 10], "RR": [10, 20, 30],
                 "LR": [30, 10, 20], "RL": [10, 30, 20]}
        self.tree.clear()
        self.selected_id = None
        for key in cases[case]:
            self.tree.insert(key, f"Employee {key}", "Demo")
        self.selected_id = self.tree.root.employee_id
        self.status.set(f"{case} test inserted {cases[case]}; final root is {self.tree.root.employee_id}.")
        self.finish_operation()

    def sequential_demo(self):
        self.tree.clear()
        self.selected_id = None
        for key in range(1010, 1080, 10):
            self.tree.insert(key, f"Employee {key}", "Demo")
        self.status.set("Sequential demo loaded: 1010, 1020, ..., 1070.")
        self.finish_operation()

    def finish_operation(self):
        self.rotation.set("Last rotation: " + self.tree.last_rotation)
        self.refresh()

    def refresh(self):
        nodes = self.tree.inorder()
        mn, mx = self.tree.minimum(), self.tree.maximum()
        self.stats["Employees"].set(str(len(nodes)))
        self.stats["Tree height"].set(str(self.tree.height(self.tree.root)))
        self.stats["Minimum ID"].set(str(mn.employee_id) if mn else "—")
        self.stats["Maximum ID"].set(str(mx.employee_id) if mx else "—")
        for item in self.table.get_children():
            self.table.delete(item)
        for n in nodes:
            self.table.insert("", "end", values=(n.employee_id, n.name, n.department,
                                                  n.height, self.tree.balance_factor(n)))
        self.inorder_text.set("Inorder traversal: " +
                              ("  →  ".join(str(n.employee_id) for n in nodes) if nodes else "—"))
        self.draw_tree()

    def draw_tree(self):
        self.canvas.delete("all")
        if not self.tree.root:
            self.canvas.configure(scrollregion=(0, 0, 800, 350))
            self.canvas.create_text(400, 170, text="AVL tree is empty\nInsert an employee to begin",
                                    fill=self.MUTED, font=("Arial", 15), justify="center")
            return
        positions, nodes, counter = {}, [], [0]
        def layout(node, depth):
            if not node:
                return
            layout(node.left, depth + 1)
            positions[node] = (60 + counter[0] * 85, 55 + depth * 105)
            nodes.append(node)
            counter[0] += 1
            layout(node.right, depth + 1)
        layout(self.tree.root, 0)
        width = max(800, 120 + (len(nodes) - 1) * 85)
        height = max(350, max(y for x, y in positions.values()) + 100)
        self.canvas.configure(scrollregion=(0, 0, width, height))
        for node in nodes:
            x, y = positions[node]
            for child in (node.left, node.right):
                if child:
                    cx, cy = positions[child]
                    self.canvas.create_line(x, y + 25, cx, cy - 25, fill="#94a3b8", width=2)
        for node in nodes:
            x, y = positions[node]
            bf = self.tree.balance_factor(node)
            fill, outline = ("#dcfce7", self.GREEN) if node.employee_id == self.selected_id else ("#dbeafe", self.BLUE)
            self.canvas.create_oval(x-35, y-27, x+35, y+27, fill=fill, outline=outline, width=2)
            self.canvas.create_text(x, y-7, text=str(node.employee_id),
                                    fill=self.TEXT, font=("Arial", 10, "bold"))
            self.canvas.create_text(x, y+10, text=f"H:{node.height} BF:{bf}",
                                    fill=self.MUTED, font=("Arial", 7))
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)


def main():
    root = tk.Tk()
    AVLEmployeeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
