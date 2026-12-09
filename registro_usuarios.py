import re
import tkinter as tk
from tkinter import messagebox, ttk
from typing import Optional, Sequence


ROLES = ("Estudiante", "Docente", "Administrativo")
INTERESTS = (
    "Programación",
    "Diseño gráfico",
    "Ciencia de datos",
    "Redes",
    "Desarrollo web",
)


def validate_registration(
    name: str,
    email: str,
    username: str,
    role: str,
    interests: Sequence[str],
    terms_accepted: bool,
) -> Optional[str]:
    """Return a user-facing validation message, or None when the data is valid."""
    if not name.strip() or not email.strip() or not username.strip():
        return "Completa el nombre, el correo electrónico y el nombre de usuario."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
        return "Ingresa un correo electrónico válido."
    if role not in ROLES:
        return "Selecciona un tipo de usuario."
    if not interests:
        return "Selecciona al menos un área de interés."
    if not terms_accepted:
        return "Debes aceptar los términos para continuar."
    return None


def validate_personal_data(
    name: str,
    email: str,
    username: str,
    role: str,
) -> Optional[str]:
    if not name.strip() or not email.strip() or not username.strip():
        return "Completa el nombre, el correo electrónico y el nombre de usuario."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
        return "Ingresa un correo electrónico válido."
    if role not in ROLES:
        return "Selecciona un tipo de usuario."
    return None


class UserRegistrationApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Registro de usuarios")
        self.root.minsize(560, 540)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.role_var = tk.StringVar()
        self.contact_var = tk.StringVar(value="Correo electrónico")
        self.terms_var = tk.BooleanVar(value=False)
        self.newsletter_var = tk.BooleanVar(value=False)
        self.current_step = 1

        self._build_interface()

    def _build_interface(self) -> None:
        container = ttk.Frame(self.root, padding=22)
        container.grid(row=0, column=0, sticky="nsew")
        container.columnconfigure(0, weight=1)

        ttk.Label(
            container,
            text="Crear una cuenta",
            font=("TkDefaultFont", 18, "bold"),
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            container,
            text="Completa tus datos y elige tus preferencias.",
        ).grid(row=1, column=0, sticky="w", pady=(2, 16))

        progress_header = ttk.Frame(container)
        progress_header.grid(row=2, column=0, sticky="ew", pady=(0, 8))
        progress_header.columnconfigure(0, weight=1)
        self.step_label = ttk.Label(progress_header, text="Paso 1 de 2: Tus datos")
        self.step_label.grid(row=0, column=0, sticky="w")
        self.progress = ttk.Progressbar(
            progress_header, maximum=2, value=1, mode="determinate"
        )
        self.progress.grid(row=0, column=1, sticky="ew", padx=(12, 0))

        pages = ttk.Frame(container)
        pages.grid(row=3, column=0, sticky="nsew", pady=(0, 12))
        pages.columnconfigure(0, weight=1)
        pages.rowconfigure(0, weight=1)
        self.pages = pages
        self.personal_page = ttk.LabelFrame(
            pages, text="Datos personales", padding=12
        )
        self.personal_page.grid(row=0, column=0, sticky="nsew")
        self.personal_page.columnconfigure(1, weight=1)
        self.name_entry = self._add_entry(self.personal_page, "Nombre completo", 0)
        self.email_entry = self._add_entry(
            self.personal_page, "Correo electrónico", 1
        )
        self.username_entry = self._add_entry(
            self.personal_page, "Nombre de usuario", 2
        )

        ttk.Label(self.personal_page, text="Tipo de usuario").grid(
            row=3, column=0, sticky="w", padx=(0, 12), pady=5
        )
        self.role_combo = ttk.Combobox(
            self.personal_page,
            textvariable=self.role_var,
            values=ROLES,
            state="readonly",
        )
        self.role_combo.grid(row=3, column=1, sticky="ew", pady=5)

        self.preferences_page = ttk.Frame(pages)
        self.preferences_page.columnconfigure(0, weight=1)
        self.preferences_page.columnconfigure(1, weight=1)

        interests_frame = ttk.LabelFrame(
            self.preferences_page,
            text="Áreas de interés (puedes elegir varias)",
            padding=10,
        )
        interests_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        interests_frame.columnconfigure(0, weight=1)
        self.interests_listbox = tk.Listbox(
            interests_frame,
            height=5,
            selectmode=tk.EXTENDED,
            exportselection=False,
        )
        for interest in INTERESTS:
            self.interests_listbox.insert(tk.END, interest)
        self.interests_listbox.grid(row=0, column=0, sticky="nsew")
        interests_scrollbar = ttk.Scrollbar(
            interests_frame,
            orient=tk.VERTICAL,
            command=self.interests_listbox.yview,
        )
        interests_scrollbar.grid(row=0, column=1, sticky="ns")
        self.interests_listbox.configure(yscrollcommand=interests_scrollbar.set)

        choices = ttk.Frame(self.preferences_page)
        choices.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        choices.columnconfigure(0, weight=1)

        contact_frame = ttk.LabelFrame(
            choices, text="Medio de contacto preferido", padding=10
        )
        contact_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Radiobutton(
            contact_frame,
            text="Correo electrónico",
            variable=self.contact_var,
            value="Correo electrónico",
        ).grid(row=0, column=0, sticky="w", pady=2)
        ttk.Radiobutton(
            contact_frame,
            text="Teléfono",
            variable=self.contact_var,
            value="Teléfono",
        ).grid(row=1, column=0, sticky="w", pady=2)

        options_frame = ttk.LabelFrame(choices, text="Opciones", padding=10)
        options_frame.grid(row=1, column=0, sticky="ew")
        ttk.Checkbutton(
            options_frame,
            text="Acepto los términos y condiciones",
            variable=self.terms_var,
        ).grid(row=0, column=0, sticky="w", pady=2)
        ttk.Checkbutton(
            options_frame,
            text="Quiero recibir novedades",
            variable=self.newsletter_var,
        ).grid(row=1, column=0, sticky="w", pady=2)

        actions = ttk.Frame(container)
        actions.grid(row=4, column=0, sticky="ew")
        actions.columnconfigure(0, weight=1)
        self.clear_button = ttk.Button(
            actions, text="Limpiar", command=self.clear_form
        )
        self.clear_button.grid(row=0, column=1, padx=(0, 8))
        self.back_button = ttk.Button(
            actions, text="Atrás", command=self.show_personal_step
        )
        self.back_button.grid(row=0, column=2, padx=(0, 8))
        self.next_button = ttk.Button(
            actions, text="Siguiente", command=self.show_preferences_step
        )
        self.next_button.grid(row=0, column=3)
        self.personal_page.tkraise()
        self._update_step_controls()

    @staticmethod
    def _add_entry(parent: ttk.LabelFrame, label: str, row: int) -> ttk.Entry:
        ttk.Label(parent, text=label).grid(
            row=row, column=0, sticky="w", padx=(0, 12), pady=5
        )
        entry = ttk.Entry(parent)
        entry.grid(row=row, column=1, sticky="ew", pady=5)
        return entry

    def submit_form(self) -> None:
        if self.current_step == 1:
            self.show_preferences_step()
            return

        selected_interests = [
            self.interests_listbox.get(index)
            for index in self.interests_listbox.curselection()
        ]
        error = validate_registration(
            name=self.name_entry.get(),
            email=self.email_entry.get(),
            username=self.username_entry.get(),
            role=self.role_combo.get(),
            interests=selected_interests,
            terms_accepted=self.terms_var.get(),
        )
        if error:
            messagebox.showwarning("Revisa el formulario", error, parent=self.root)
            return

        summary = (
            f"Nombre: {self.name_entry.get().strip()}\n"
            f"Correo: {self.email_entry.get().strip()}\n"
            f"Usuario: {self.username_entry.get().strip()}\n"
            f"Tipo: {self.role_combo.get()}\n"
            f"Intereses: {', '.join(selected_interests)}\n"
            f"Contacto preferido: {self.contact_var.get()}\n"
            f"Recibir novedades: "
            f"{'Sí' if self.newsletter_var.get() else 'No'}\n\n"
            "¿Confirmas la creación de la cuenta?"
        )
        if messagebox.askyesno("Confirmar registro", summary, parent=self.root):
            self.show_animated_confirmation()

    def show_personal_step(self) -> None:
        self.current_step = 1
        self.personal_page.tkraise()
        self._update_step_controls()
        self.name_entry.focus_set()

    def show_preferences_step(self) -> None:
        error = validate_personal_data(
            name=self.name_entry.get(),
            email=self.email_entry.get(),
            username=self.username_entry.get(),
            role=self.role_combo.get(),
        )
        if error:
            messagebox.showwarning("Revisa tus datos", error, parent=self.root)
            return

        self.current_step = 2
        self.preferences_page.grid(row=0, column=0, sticky="nsew")
        self.preferences_page.tkraise()
        self._update_step_controls()

    def _update_step_controls(self) -> None:
        if self.current_step == 1:
            self.step_label.configure(text="Paso 1 de 2: Tus datos")
            self.progress.configure(value=1)
            self.back_button.grid_remove()
            self.next_button.configure(text="Siguiente", command=self.submit_form)
        else:
            self.step_label.configure(text="Paso 2 de 2: Tus preferencias")
            self.progress.configure(value=2)
            self.back_button.grid(row=0, column=2, padx=(0, 8))
            self.next_button.configure(text="Crear cuenta", command=self.submit_form)

    def show_animated_confirmation(self) -> None:
        window = tk.Toplevel(self.root)
        window.title("Registro confirmado")
        window.transient(self.root)
        window.resizable(False, False)
        window.columnconfigure(0, weight=1)

        canvas = tk.Canvas(
            window,
            width=100,
            height=100,
            highlightthickness=0,
            background=window.cget("background"),
        )
        canvas.grid(row=0, column=0, padx=24, pady=(20, 6))
        ttk.Label(
            window,
            text="¡Registro confirmado!",
            font=("TkDefaultFont", 14, "bold"),
        ).grid(row=1, column=0, padx=20, pady=4)
        ttk.Label(
            window, text="Tus datos se confirmaron correctamente."
        ).grid(row=2, column=0, padx=20, pady=(0, 14))
        ttk.Button(window, text="Cerrar", command=window.destroy).grid(
            row=3, column=0, pady=(0, 18)
        )

        window.update_idletasks()
        width = window.winfo_width()
        height = window.winfo_height()
        if self.root.winfo_viewable():
            x = self.root.winfo_rootx() + (self.root.winfo_width() - width) // 2
            y = self.root.winfo_rooty() + (self.root.winfo_height() - height) // 2
        else:
            x = (window.winfo_screenwidth() - width) // 2
            y = (window.winfo_screenheight() - height) // 2
        x = max(0, min(x, window.winfo_screenwidth() - width))
        y = max(0, min(y, window.winfo_screenheight() - height))
        window.geometry(f"+{x}+{y}")
        window.update_idletasks()
        frame_offset_x = window.winfo_rootx() - x
        frame_offset_y = window.winfo_rooty() - y
        frame_x = max(
            0,
            min(x - frame_offset_x, window.winfo_screenwidth() - width),
        )
        frame_y = max(
            0,
            min(y - frame_offset_y, window.winfo_screenheight() - height),
        )
        window.geometry(f"+{frame_x}+{frame_y}")

        canvas.create_oval(10, 10, 90, 90, outline="#2e8b57", width=4)
        check = canvas.create_line(
            31,
            51,
            31,
            51,
            fill="#2e8b57",
            width=5,
            capstyle=tk.ROUND,
            joinstyle=tk.ROUND,
        )

        def animate_check(progress: int = 0) -> None:
            if not window.winfo_exists():
                return
            fraction = min(progress / 12, 1)
            if fraction <= 0.5:
                segment = fraction * 2
                end_x = 31 + (47 - 31) * segment
                end_y = 51 + (67 - 51) * segment
                coords = (31, 51, end_x, end_y)
            else:
                segment = (fraction - 0.5) * 2
                start_x = 47 + (70 - 47) * segment
                start_y = 67 + (39 - 67) * segment
                coords = (31, 51, 47, 67, start_x, start_y)
            canvas.coords(check, *coords)
            if progress < 12:
                window.after(25, animate_check, progress + 1)

        window.after(80, animate_check)

    def clear_form(self) -> None:
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.username_entry.delete(0, tk.END)
        self.role_combo.set("")
        self.interests_listbox.selection_clear(0, tk.END)
        self.contact_var.set("Correo electrónico")
        self.terms_var.set(False)
        self.newsletter_var.set(False)
        self.show_personal_step()


def main() -> None:
    root = tk.Tk()
    UserRegistrationApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
