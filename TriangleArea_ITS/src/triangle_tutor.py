# triangle_tutor.py
from owlready2 import (
    get_ontology,
    sync_reasoner_pellet,
    destroy_entity
)
import random

class TriangleTutor:
    def __init__(self, ontology_path="../ontology/triangle_ontology.owl"):
        """
        Load the ontology and set up the tutoring engine.
        """
        self.onto = get_ontology(ontology_path).load()

        # Track current randomly-generated problem (if user uses New Problem)
        self.current_base = None
        self.current_height = None
        self.current_area = None

        # Track tutoring stage (for multi-step tutoring, if needed)
        self.stage = 1

    # ----------------------------------------------------------
    # Helper: attempt to parse a float safely
    # ----------------------------------------------------------
    def parse_float(self, s):
        try:
            return float(s)
        except Exception:
            return None

    # ----------------------------------------------------------
    # Generate a new random triangle problem
    # ----------------------------------------------------------
    def generate_problem(self):
        self.current_base = random.randint(5, 15)
        self.current_height = random.randint(3, 12)
        self.current_area = 0.5 * self.current_base * self.current_height

        return {
            "base": self.current_base,
            "height": self.current_height,
            "area": self.current_area
        }

    # ----------------------------------------------------------
    # SWRL Reasoner-Based Attempt Checker
    # ----------------------------------------------------------
    def check_attempt_with_reasoner(self, base_val, height_val, area_val):
        """
        Executes SWRL rules via Owlready2's SWRL engine.
        HermiT cannot handle built-ins, so this approach is required.
        """
        onto = self.onto

        # Create temporary individuals
        suffix = "Attempt"

        # Base measurement
        bm = onto.Measurement(f"BaseValue_{suffix}")
        bm.hasValue = [float(base_val)]

        # Height measurement
        hm = onto.Measurement(f"HeightValue_{suffix}")
        hm.hasValue = [float(height_val)]

        # Base and Height objects
        b = onto.Base(f"Base_{suffix}")
        b.hasMeasurement = [bm]

        h = onto.Height(f"Height_{suffix}")
        h.hasMeasurement = [hm]

        # Triangle instance
        tri = onto.Triangle(f"Triangle_{suffix}")
        tri.hasBase = [b]
        tri.hasHeight = [h]

        # Area Calculation
        ac = onto.AreaCalculation(f"AreaCalc_{suffix}")
        ac.calculatedArea = [float(area_val)]
        tri.requiresComponent = [ac]

        # Run Owlready2 SWRL Reasoner (Pellet mode)
        try:
            sync_reasoner_pellet(infer_property_values=True)
        except Exception:
            # If Pellet fails, fallback to pure arithmetic
            correct_area = 0.5 * float(base_val) * float(height_val)
            destroy_entity(ac); destroy_entity(tri)
            destroy_entity(b); destroy_entity(h)
            destroy_entity(bm); destroy_entity(hm)

            if abs(correct_area - float(area_val)) <= 0.01:
                return "correct"
            else:
                return "procedural_error"

        # Check inferred types
        inferred_classes = [cls.name for cls in ac.is_a]

        # Clean up temporary individuals
        destroy_entity(ac)
        destroy_entity(tri)
        destroy_entity(b)
        destroy_entity(h)
        destroy_entity(bm)
        destroy_entity(hm)

        # Interpret results
        if "CorrectSolution" in inferred_classes:
            return "correct"
        if "ProceduralError" in inferred_classes:
            return "procedural_error"

        return "none"  # fallback

    # ----------------------------------------------------------
    # Main Evaluation Logic
    # ----------------------------------------------------------
    def evaluate_answer(self, base_s, height_s, area_s, height_is_perp):
        """
        Combines input validation, conceptual checking, and SWRL-based inference.
        """

        # Use pre-generated values if available
        if self.current_base is not None and self.current_height is not None:
            base = self.current_base
            height = self.current_height
        else:
            base = self.parse_float(base_s)
            height = self.parse_float(height_s)

        area = self.parse_float(area_s)

        # Input validation
        if base is None or height is None:
            return {
                "status": "error",
                "message": "Please enter numeric values for base and height."
            }

        if base <= 0 or height <= 0:
            return {
                "status": "error",
                "message": "Base and height must be positive numbers."
            }

        if area is None:
            return {
                "status": "incomplete",
                "message": "Please enter your area answer before submitting."
            }

        # Conceptual error check: height must be perpendicular
        if not height_is_perp:
            return {
                "status": "conceptual_error",
                "message": "The height must be perpendicular to the base to calculate area."
            }

        # Run ontology-driven SWRL reasoning for procedural accuracy
        reasoner_result = self.check_attempt_with_reasoner(base, height, area)

        if reasoner_result == "correct":
            return {"status": "correct", "message": "Correct! Well done."}

        if reasoner_result == "procedural_error":
            correct_area = 0.5 * base * height
            return {
                "status": "procedural_error",
                "message": f"Incorrect. The correct area is {correct_area:.2f}. Try revisiting the formula."
            }

        # Fallback: simple check
        correct_area = 0.5 * base * height
        if abs(correct_area - area) <= 0.01:
            return {"status": "correct", "message": "Correct!"}
        else:
            return {
                "status": "procedural_error",
                "message": f"Incorrect. Expected {correct_area:.2f}."
            }

    # ----------------------------------------------------------
    # Hint Logic
    # ----------------------------------------------------------
    def get_hint(self, level=1):
        if level == 1:
            return "Conceptual hint: The height must be perpendicular to the base."
        return "Procedural hint: Use Area = 0.5 × base × height."
