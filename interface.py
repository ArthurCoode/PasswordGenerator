
import tkinter as tk
from tkinter import ttk

from generator import generate_password, evaluate_password


# ==========================================================
# PALETA DE CORES
# ==========================================================

BG = "#14121C"
CARD = "#1E1A2B"
FIELD = "#2A2440"

ACCENT = "#7C5CFF"
ACCENT_HOVER = "#9279FF"
ACCENT_TEXT = "#B9A7FF"

TEXT = "#FFFFFF"
MUTED = "#8E88A3"

GREEN = "#4CC38A"
YELLOW = "#F0B64A"
RED = "#EF5B5B"

LEVEL_COLORS = {
    "Fraca": RED,
    "Média": YELLOW,
    "Forte": GREEN
}

EMPTY_HISTORY = "Nenhuma senha gerada ainda."


# ==========================================================
# APLICAÇÃO
# ==========================================================

class PasswordGeneratorApp:

    def __init__(self, root):
        self.root = root

        # Configurações da janela
        self.root.title("Password Generator")
        self.root.geometry("520x740")
        self.root.configure(bg=BG)
        self.root.minsize(520, 700)
        self.root.resizable(False, True)

        # Variáveis das configurações
        self.password_length = tk.IntVar(value=16)

        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_digits = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)

        # Histórico em memória
        self.password_history = []

        # Controle do feedback de cópia
        self.copy_feedback_job = None

        # Inicialização
        self.configure_styles()
        self.create_widgets()

        # Abre a aplicação com uma senha pronta
        self.generate()

    # ======================================================
    # ESTILOS E COMPONENTES REUTILIZÁVEIS
    # ======================================================

    def configure_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "Strength.Horizontal.TProgressbar",
            troughcolor=FIELD,
            background=ACCENT,
            bordercolor=FIELD,
            lightcolor=ACCENT,
            darkcolor=ACCENT,
            thickness=8
        )

        self.style.configure(
            "Length.Horizontal.TScale",
            background=ACCENT,
            troughcolor=FIELD,
            bordercolor=CARD,
            lightcolor=ACCENT,
            darkcolor=ACCENT
        )

    def create_card(self, title, hint="", expand=False):
        card = tk.Frame(
            self.main_frame,
            bg=CARD,
            padx=20,
            pady=16
        )

        card.pack(
            fill="both" if expand else "x",
            expand=expand,
            pady=(0, 14)
        )

        header = tk.Frame(card, bg=CARD)
        header.pack(fill="x", pady=(0, 12))

        tk.Label(
            header,
            text=title,
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=TEXT
        ).pack(side="left")

        tk.Label(
            header,
            text=hint,
            font=("Segoe UI", 9),
            bg=CARD,
            fg=MUTED
        ).pack(side="right")

        return card

    def create_button(self, parent, text, command, primary=False):
        bg = ACCENT if primary else FIELD
        hover = ACCENT_HOVER if primary else "#38305C"
        fg = TEXT if primary else ACCENT_TEXT

        button = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 11, "bold"),
            bg=bg,
            fg=fg,
            activebackground=hover,
            activeforeground=TEXT,
            relief="flat",
            bd=0,
            cursor="hand2",
            pady=11,
            command=command
        )

        # Efeito hover
        button.bind(
            "<Enter>",
            lambda event: button.config(bg=hover)
        )

        button.bind(
            "<Leave>",
            lambda event: button.config(bg=bg)
        )

        return button

    def create_widgets(self):
        self.main_frame = tk.Frame(
            self.root,
            bg=BG,
            padx=30,
            pady=24
        )

        self.main_frame.pack(fill="both", expand=True)

        self.create_header()
        self.create_password_panel()
        self.create_settings_panel()
        self.create_history_panel()

    # ======================================================
    # PAINÉIS
    # ======================================================

    def create_header(self):
        tk.Label(
            self.main_frame,
            text="Password Generator",
            font=("Segoe UI", 22, "bold"),
            bg=BG,
            fg=ACCENT_TEXT
        ).pack(anchor="w")

        tk.Label(
            self.main_frame,
            text="Gere senhas seguras e personalize sua proteção.",
            font=("Segoe UI", 10),
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", pady=(4, 20))

    def create_password_panel(self):
        card = self.create_card("Sua senha")

        self.password_entry = tk.Entry(
            card,
            font=("Consolas", 18, "bold"),
            bg=FIELD,
            fg=TEXT,
            readonlybackground=FIELD,
            state="readonly",
            relief="flat",
            bd=0,
            highlightthickness=0,
            justify="center"
        )

        self.password_entry.pack(fill="x", ipady=14)

        # Botões
        buttons = tk.Frame(card, bg=CARD)
        buttons.pack(fill="x", pady=(12, 0))

        buttons.columnconfigure(0, weight=2)
        buttons.columnconfigure(1, weight=1)

        self.create_button(
            buttons,
            "Gerar nova senha",
            self.generate,
            primary=True
        ).grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 8)
        )

        self.copy_button = self.create_button(
            buttons,
            "Copiar",
            self.copy_password
        )

        self.copy_button.grid(
            row=0,
            column=1,
            sticky="ew"
        )

        # Indicador de força
        strength_header = tk.Frame(card, bg=CARD)
        strength_header.pack(fill="x", pady=(18, 6))

        tk.Label(
            strength_header,
            text="Força da senha",
            font=("Segoe UI", 9),
            bg=CARD,
            fg=MUTED
        ).pack(side="left")

        self.strength_label = tk.Label(
            strength_header,
            text="",
            font=("Segoe UI", 10, "bold"),
            bg=CARD,
            fg=ACCENT_TEXT
        )

        self.strength_label.pack(side="right")

        self.strength_bar = ttk.Progressbar(
            card,
            orient="horizontal",
            mode="determinate",
            maximum=100,
            value=0,
            style="Strength.Horizontal.TProgressbar"
        )

        self.strength_bar.pack(fill="x")

        self.strength_description = tk.Label(
            card,
            text="",
            font=("Segoe UI", 9),
            bg=CARD,
            fg=MUTED,
            wraplength=420,
            justify="left"
        )

        self.strength_description.pack(
            anchor="w",
            pady=(8, 0)
        )

    def create_settings_panel(self):
        card = self.create_card("Configurações")

        # Comprimento
        length_row = tk.Frame(card, bg=CARD)
        length_row.pack(fill="x")

        tk.Label(
            length_row,
            text="Comprimento",
            font=("Segoe UI", 10),
            bg=CARD,
            fg=MUTED
        ).pack(side="left")

        tk.Label(
            length_row,
            textvariable=self.password_length,
            font=("Segoe UI", 14, "bold"),
            bg=CARD,
            fg=ACCENT_TEXT
        ).pack(side="right")

        # Slider
        slider_row = tk.Frame(card, bg=CARD)
        slider_row.pack(fill="x", pady=(8, 18))

        slider_row.columnconfigure(1, weight=1)

        minus_button = self.create_button(
            slider_row,
            "−",
            lambda: self.set_length(self.password_length.get() - 1)
        )

        minus_button.config(width=3, pady=4)
        minus_button.grid(row=0, column=0)

        self.length_scale = ttk.Scale(
            slider_row,
            from_=8,
            to=64,
            orient="horizontal",
            value=self.password_length.get(),
            style="Length.Horizontal.TScale",
            cursor="hand2",
            command=self.set_length
        )

        self.length_scale.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=12
        )

        plus_button = self.create_button(
            slider_row,
            "+",
            lambda: self.set_length(self.password_length.get() + 1)
        )

        plus_button.config(width=3, pady=4)
        plus_button.grid(row=0, column=2)

        # Tipos de caracteres
        tk.Label(
            card,
            text="Tipos de caracteres",
            font=("Segoe UI", 10),
            bg=CARD,
            fg=MUTED
        ).pack(anchor="w", pady=(0, 8))

        chips = tk.Frame(card, bg=CARD)
        chips.pack(fill="x")

        options = [
            ("A-Z", self.include_uppercase),
            ("a-z", self.include_lowercase),
            ("0-9", self.include_digits),
            ("!@#", self.include_symbols)
        ]

        for column, (text, variable) in enumerate(options):
            chips.columnconfigure(
                column,
                weight=1,
                uniform="chip"
            )

            tk.Checkbutton(
                chips,
                text=text,
                variable=variable,
                indicatoron=False,
                font=("Consolas", 12, "bold"),
                bg=FIELD,
                fg=TEXT,
                selectcolor=ACCENT,
                activebackground=ACCENT_HOVER,
                activeforeground=TEXT,
                offrelief="flat",
                relief="flat",
                bd=0,
                cursor="hand2",
                pady=8
            ).grid(
                row=0,
                column=column,
                sticky="ew",
                padx=(0 if column == 0 else 6, 0)
            )

    def create_history_panel(self):
        card = self.create_card(
            "Histórico",
            hint="Duplo clique para copiar",
            expand=True
        )

        self.history_listbox = tk.Listbox(
            card,
            height=4,
            font=("Consolas", 11),
            bg=FIELD,
            fg=TEXT,
            selectbackground=ACCENT,
            selectforeground=TEXT,
            activestyle="none",
            relief="flat",
            bd=0,
            highlightthickness=0
        )

        self.history_listbox.pack(
            fill="both",
            expand=True
        )

        self.history_listbox.bind(
            "<Double-Button-1>",
            self.copy_from_history
        )

        tk.Button(
            card,
            text="Limpar histórico",
            font=("Segoe UI", 9),
            bg=CARD,
            fg=MUTED,
            activebackground=CARD,
            activeforeground=ACCENT_TEXT,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.clear_history
        ).pack(anchor="e", pady=(10, 0))

        self.refresh_history()

    # ======================================================
    # GERAÇÃO E AVALIAÇÃO
    # ======================================================

    def generate(self):
        try:
            password = generate_password(
                length=self.password_length.get(),
                include_uppercase=self.include_uppercase.get(),
                include_lowercase=self.include_lowercase.get(),
                include_digits=self.include_digits.get(),
                include_symbols=self.include_symbols.get()
            )

            evaluation = evaluate_password(password)

            self.show_password(password)
            self.add_to_history(password)
            self.update_strength(evaluation)

        except (ValueError, TypeError) as error:
            self.show_password("")
            self.show_error(str(error))

    def set_length(self, value):
        # Mantém o valor entre 8 e 64
        length = max(8, min(64, round(float(value))))

        if length == self.password_length.get():
            return

        self.password_length.set(length)

    def show_password(self, password):
        self.password_entry.config(state="normal")

        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)

        self.password_entry.config(state="readonly")

    def update_strength(self, evaluation):
        score = evaluation["score"]
        max_score = evaluation["max_score"]
        level = evaluation["level"]

        percentage = (score / max_score) * 100

        color = LEVEL_COLORS.get(level, GREEN)

        self.strength_label.config(
            text=level,
            fg=color
        )

        self.strength_bar["value"] = percentage

        self.style.configure(
            "Strength.Horizontal.TProgressbar",
            background=color,
            lightcolor=color,
            darkcolor=color
        )

        self.strength_description.config(
            text="  •  ".join(evaluation["details"])
        )

    def show_error(self, message):
        self.strength_label.config(
            text="Configuração inválida",
            fg=RED
        )

        self.strength_bar["value"] = 0

        self.strength_description.config(
            text=message
        )

    # ======================================================
    # HISTÓRICO
    # ======================================================

    def add_to_history(self, password):
        # Evita repetir a senha que acabou de ser gerada
        if (
            self.password_history
            and self.password_history[0] == password
        ):
            return

        self.password_history.insert(0, password)

        # Mantém somente as 10 últimas senhas
        del self.password_history[10:]

        self.refresh_history()

    def clear_history(self):
        self.password_history.clear()
        self.refresh_history()

    def refresh_history(self):
        self.history_listbox.delete(0, tk.END)

        history = self.password_history or [EMPTY_HISTORY]

        for password in history:
            self.history_listbox.insert(tk.END, password)

    # ======================================================
    # ÁREA DE TRANSFERÊNCIA
    # ======================================================

    def copy_to_clipboard(self, password):
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update()

            # Cancela um feedback anterior, se ainda estiver ativo
            if self.copy_feedback_job is not None:
                self.root.after_cancel(self.copy_feedback_job)

            self.copy_button.config(
                text="Copiado ✓",
                fg=GREEN
            )

            self.copy_feedback_job = self.root.after(
                1500,
                self.reset_copy_button
            )

        except tk.TclError:
            self.show_error(
                "Não foi possível copiar a senha para a área de transferência."
            )

    def reset_copy_button(self):
        self.copy_button.config(
            text="Copiar",
            fg=ACCENT_TEXT
        )

        self.copy_feedback_job = None

    def copy_password(self):
        password = self.password_entry.get()

        if not password:
            return

        self.copy_to_clipboard(password)

    def copy_from_history(self, event):
        selection = self.history_listbox.curselection()

        if not selection or not self.password_history:
            return

        index = selection[0]

        password = self.password_history[index]

        self.copy_to_clipboard(password)
