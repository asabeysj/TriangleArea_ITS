import customtkinter as ctk
from triangle_tutor import TriangleTutor

ctk.set_appearance_mode("light")   # or "dark"
ctk.set_default_color_theme("blue")

class TutorUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.tutor = TriangleTutor()
        self.title("Triangle Area Intelligent Tutor")
        self.geometry("600x400")

        # --- Title ---
        title = ctk.CTkLabel(self, text="Triangle Area Tutor", font=("Arial", 22, "bold"))
        title.pack(pady=10)

        # --- Inputs Frame ---
        input_frame = ctk.CTkFrame(self)
        input_frame.pack(pady=10)

        # Base
        ctk.CTkLabel(input_frame, text="Base:").grid(row=0, column=0, pady=5, sticky="e")
        self.base_entry = ctk.CTkEntry(input_frame, width=120)
        self.base_entry.grid(row=0, column=1, pady=5)

        # Height
        ctk.CTkLabel(input_frame, text="Height:").grid(row=1, column=0, pady=5, sticky="e")
        self.height_entry = ctk.CTkEntry(input_frame, width=120)
        self.height_entry.grid(row=1, column=1, pady=5)

        # Perpendicular checkbox
        self.height_perp_var = ctk.BooleanVar(value=True)
        self.perp_check = ctk.CTkCheckBox(input_frame, text="Height is perpendicular", variable=self.height_perp_var)
        self.perp_check.grid(row=2, column=0, columnspan=2, pady=5)

        # Area input
        ctk.CTkLabel(input_frame, text="Your Area:").grid(row=3, column=0, pady=5, sticky="e")
        self.area_entry = ctk.CTkEntry(input_frame, width=120)
        self.area_entry.grid(row=3, column=1, pady=5)

        # --- Buttons ---
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=10)

        ctk.CTkButton(button_frame, text="Submit", command=self.submit_answer).grid(row=0, column=0, padx=5)
        ctk.CTkButton(button_frame, text="Hint", command=self.show_hint).grid(row=0, column=1, padx=5)
        ctk.CTkButton(button_frame, text="New Problem", command=self.new_problem).grid(row=0, column=2, padx=5)

        # Feedback Box
        self.feedback_box = ctk.CTkTextbox(self, width=500, height=150)
        self.feedback_box.pack(pady=10)
        self.feedback_box.insert("end", "Click 'New Problem' to begin.")
        self.feedback_box.configure(state="disabled")

    def show_message(self, text):
        self.feedback_box.configure(state="normal")
        self.feedback_box.delete("1.0", "end")
        self.feedback_box.insert("end", text)
        self.feedback_box.configure(state="disabled")

    def submit_answer(self):
        base = self.base_entry.get()
        height = self.height_entry.get()
        area = self.area_entry.get()
        height_is_perp = self.height_perp_var.get()

        result = self.tutor.evaluate_answer(base, height, area, height_is_perp)
        self.show_message(result["message"])

    def show_hint(self):
        hint = self.tutor.get_hint()
        self.show_message(hint)

    def new_problem(self):
        problem = self.tutor.generate_problem()

        self.base_entry.delete(0, "end")
        self.height_entry.delete(0, "end")

        self.base_entry.insert(0, str(problem["base"]))
        self.height_entry.insert(0, str(problem["height"]))

        self.area_entry.delete(0, "end")

        self.show_message(
            f"New problem generated!\n\nBase = {problem['base']}\nHeight = {problem['height']}\n\nCompute the area."
        )

if __name__ == "__main__":
    app = TutorUI()
    app.mainloop()
