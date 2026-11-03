
import tkinter as tk
from tkinter import ttk, messagebox

from generator import generate_password, evaluate_password


class PasswordGeneratorApp:

    def __init__(self, root):
        self.root = root

        # Configurações da janela
        self.root.title("Password Generator")
        self.root.geometry("600x750")
        self.root.configure(bg="#17151F")
        self.root.minsize(500, 650)

        # Variáveis das configurações
        self.password_length = tk.IntVar(value=16)
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_digits = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)

        # Histórico em memória
        self.password_history = []

        # Configurar estilos
        self.configure_styles()

        # Criar os componentes
        self.create_widgets()

    def configure_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "TFrame",
            background="#17151F"
        )

        self.style.configure(
            "Strength.Horizontal.TProgressbar",
            troughcolor="#292238",
            background="#7548D8",
            bordercolor="#292238",
            lightcolor="#7548D8",
            darkcolor="#7548D8"
        )

    def create_widgets(self):

        self.container = tk.Frame(
            self.root,
            bg="#17151F"
        )

        self.container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            self.container,
            bg="#17151F",
            highlightthickness=0
        )

        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = ttk.Scrollbar(
            self.container,
            orient="vertical",
            command=self.canvas.yview
        )

        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.main_frame = tk.Frame(
            self.canvas,
            bg="#17151F",
            padx=35,
            pady=30
        )

        self.main_frame_window = self.canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        self.main_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_main_frame
        )

        self.root.bind(
            "<MouseWheel>",
            self.on_mousewheel
        )

        self.create_header()
        self.create_password_panel()
        self.create_settings_panel()
        self.create_strength_panel()
        self.create_history_panel()

    def update_scroll_region(self, event):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_main_frame(self, event):
        self.canvas.itemconfigure(
            self.main_frame_window,
            width=event.width
        )

    def on_mousewheel(self, event):
        self.canvas.yview_scroll(
            int(-event.delta / 120),
            "units"
        )

    def create_header(self):

        title = tk.Label(
            self.main_frame,
            text="Password Generator",
            font=("Segoe UI", 24, "bold"),
            bg="#17151F",
            fg="#B49AFF"
        )

        title.pack(anchor="w")

        subtitle = tk.Label(
            self.main_frame,
            text="Gere senhas seguras e personalize sua proteção.",
            font=("Segoe UI", 10),
            bg="#17151F",
            fg="#A09AAA"
        )

        subtitle.pack(anchor="w", pady=(5, 25))

    def create_password_panel(self):

        self.password_frame = tk.Frame(
            self.main_frame,
            bg="#211B2D",
            padx=20,
            pady=20
        )

        self.password_frame.pack(fill="x")

        password_title = tk.Label(
            self.password_frame,
            text="Sua senha",
            font=("Segoe UI", 12, "bold"),
            bg="#211B2D",
            fg="#FFFFFF"
        )

        password_title.pack(anchor="w")

        self.password_entry = tk.Entry(
            self.password_frame,
            font=("Consolas", 16),
            bg="#292238",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            relief="flat",
            justify="center"
        )

        self.password_entry.pack(
            fill="x",
            pady=(15, 15),
            ipady=12
        )

        generate_button = tk.Button(
            self.password_frame,
            text="Gerar senha",
            font=("Segoe UI", 11, "bold"),
            bg="#7548D8",
            fg="#FFFFFF",
            activebackground="#8B63E6",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self.generate
        )

        generate_button.pack(fill="x")

        # Botão para copiar senha
        copy_button = tk.Button(
            self.password_frame,
            text="Copiar senha",
            font=("Segoe UI", 10, "bold"),
            bg="#292238",
            fg="#B49AFF",
            activebackground="#7548D8",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=9,
            command=self.copy_password
        )

        copy_button.pack(fill="x", pady=(10, 0))

    def create_settings_panel(self):

        self.settings_frame = tk.Frame(
            self.main_frame,
            bg="#211B2D",
            padx=20,
            pady=20
        )

        self.settings_frame.pack(fill="x", pady=(20, 0))

        settings_title = tk.Label(
            self.settings_frame,
            text="Configurações da senha",
            font=("Segoe UI", 12, "bold"),
            bg="#211B2D",
            fg="#FFFFFF"
        )

        settings_title.pack(anchor="w", pady=(0, 15))

        length_header = tk.Frame(
            self.settings_frame,
            bg="#211B2D"
        )

        length_header.pack(fill="x")

        length_label = tk.Label(
            length_header,
            text="Comprimento",
            font=("Segoe UI", 10),
            bg="#211B2D",
            fg="#FFFFFF"
        )

        length_label.pack(side="left")

        self.length_value_label = tk.Label(
            length_header,
            textvariable=self.password_length,
            font=("Segoe UI", 10, "bold"),
            bg="#211B2D",
            fg="#B49AFF"
        )

        self.length_value_label.pack(side="right")

        length_slider = tk.Scale(
            self.settings_frame,
            from_=8,
            to=64,
            orient="horizontal",
            variable=self.password_length,
            bg="#211B2D",
            fg="#FFFFFF",
            troughcolor="#7548D8",
            activebackground="#B49AFF",
            highlightthickness=0,
            bd=0,
            showvalue=False
        )

        length_slider.pack(fill="x", pady=(5, 20))

        categories_label = tk.Label(
            self.settings_frame,
            text="Tipos de caracteres",
            font=("Segoe UI", 10, "bold"),
            bg="#211B2D",
            fg="#FFFFFF"
        )

        categories_label.pack(anchor="w", pady=(0, 10))

        checkbox_options = [
            ("Letras maiúsculas (A-Z)", self.include_uppercase),
            ("Letras minúsculas (a-z)", self.include_lowercase),
            ("Números (0-9)", self.include_digits),
            ("Símbolos (!@#$...)", self.include_symbols)
        ]

        for text, variable in checkbox_options:

            checkbox = tk.Checkbutton(
                self.settings_frame,
                text=text,
                variable=variable,
                font=("Segoe UI", 10),
                bg="#211B2D",
                fg="#FFFFFF",
                activebackground="#211B2D",
                activeforeground="#B49AFF",
                selectcolor="#292238",
                cursor="hand2",
                anchor="w"
            )

            checkbox.pack(fill="x", pady=3)

    def create_strength_panel(self):

        self.strength_frame = tk.Frame(
            self.main_frame,
            bg="#211B2D",
            padx=20,
            pady=20
        )

        self.strength_frame.pack(fill="x", pady=(20, 0))

        strength_title = tk.Label(
            self.strength_frame,
            text="Força da senha",
            font=("Segoe UI", 12, "bold"),
            bg="#211B2D",
            fg="#FFFFFF"
        )

        strength_title.pack(anchor="w")

        self.strength_label = tk.Label(
            self.strength_frame,
            text="Aguardando geração",
            font=("Segoe UI", 10, "bold"),
            bg="#211B2D",
            fg="#B49AFF"
        )

        self.strength_label.pack(anchor="w", pady=(10, 5))

        self.strength_bar = ttk.Progressbar(
            self.strength_frame,
            orient="horizontal",
            mode="determinate",
            maximum=100,
            value=0,
            style="Strength.Horizontal.TProgressbar"
        )

        self.strength_bar.pack(fill="x", pady=(5, 10))

        self.strength_description = tk.Label(
            self.strength_frame,
            text="Gere uma senha para visualizar sua avaliação.",
            font=("Segoe UI", 9),
            bg="#211B2D",
            fg="#A09AAA",
            wraplength=450,
            justify="left"
        )

        self.strength_description.pack(anchor="w")

    def create_history_panel(self):

        self.history_frame = tk.Frame(
            self.main_frame,
            bg="#211B2D",
            padx=20,
            pady=20
        )

        self.history_frame.pack(fill="x", pady=(20, 0))

        history_header = tk.Frame(
            self.history_frame,
            bg="#211B2D"
        )

        history_header.pack(fill="x", pady=(0, 15))

        history_title = tk.Label(
            history_header,
            text="Histórico de senhas",
            font=("Segoe UI", 12, "bold"),
            bg="#211B2D",
            fg="#FFFFFF"
        )

        history_title.pack(side="left")

        self.history_listbox = tk.Listbox(
            self.history_frame,
            height=5,
            font=("Consolas", 10),
            bg="#292238",
            fg="#FFFFFF",
            selectbackground="#7548D8",
            selectforeground="#FFFFFF",
            relief="flat",
            highlightthickness=0
        )

        self.history_listbox.pack(fill="x")

        self.history_listbox.insert(
            tk.END,
            "Nenhuma senha gerada ainda."
        )

        clear_button = tk.Button(
            self.history_frame,
            text="Limpar histórico",
            font=("Segoe UI", 9),
            bg="#292238",
            fg="#B49AFF",
            activebackground="#7548D8",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            command=self.clear_history,
            pady=8
        )

        clear_button.pack(
            anchor="e",
            pady=(12, 0)
        )

    def generate(self):

        try:
            password = generate_password(
                length=self.password_length.get(),
                include_uppercase=self.include_uppercase.get(),
                include_lowercase=self.include_lowercase.get(),
                include_digits=self.include_digits.get(),
                include_symbols=self.include_symbols.get()
            )

            self.password_entry.delete(0, tk.END)
            self.password_entry.insert(0, password)

            self.add_to_history(password)

            evaluation = evaluate_password(password)

            self.update_strength(evaluation)

        except (ValueError, TypeError) as error:
            messagebox.showwarning(
                "Configuração inválida",
                str(error)
            )

    def update_strength(self, evaluation):

        score = evaluation["score"]
        max_score = evaluation["max_score"]
        level = evaluation["level"]

        percentage = (score / max_score) * 100

        if level == "Fraca":
            color = "#E05252"

        elif level == "Média":
            color = "#E5A63B"

        else:
            color = "#4CAF78"

        self.strength_label.config(
            text=f"Força: {level}",
            fg=color
        )

        self.strength_bar["value"] = percentage

        self.style.configure(
            "Strength.Horizontal.TProgressbar",
            background=color,
            lightcolor=color,
            darkcolor=color
        )

        description = "\n".join(evaluation["details"])

        self.strength_description.config(
            text=description
        )

    def add_to_history(self, password):

        if self.history_listbox.size() == 1:
            if self.history_listbox.get(0) == "Nenhuma senha gerada ainda.":
                self.history_listbox.delete(0, tk.END)

        self.password_history.insert(0, password)

        self.history_listbox.insert(0, password)

        if len(self.password_history) > 10:
            self.password_history.pop()
            self.history_listbox.delete(tk.END)

    def clear_history(self):

        self.password_history.clear()

        self.history_listbox.delete(
            0,
            tk.END
        )

        self.history_listbox.insert(
            tk.END,
            "Nenhuma senha gerada ainda."
        )

    def copy_password(self):

        # Obter a senha exibida no campo
        password = self.password_entry.get()

        # Verificar se existe uma senha
        if not password:
            messagebox.showwarning(
                "Atenção",
                "Gere uma senha antes de copiá-la."
            )
            return

        # Copiar para a área de transferência
        self.root.clipboard_clear()
        self.root.clipboard_append(password)

        # Garantir que o conteúdo permaneça disponível
        self.root.update()

        messagebox.showinfo(
            "Sucesso",
            "Senha copiada para a área de transferência!"
        )


if __name__ == "__main__":
    root = tk.Tk()

    app = PasswordGeneratorApp(root)

    root.mainloop()
