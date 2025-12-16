# test_reasoner.py
import sys
import traceback
import uuid
from owlready2 import get_ontology, sync_reasoner_pellet, destroy_entity

ONTO_PATH = "triangle_ontology.owl"   # adjust if your file name differs


def run_attempt_test(base_val, height_val, area_val, mark_perp=True):
    """
    Create temporary individuals, run reasoner, check inferred classes on AreaCalculation.
    Returns string: "correct", "procedural_error", "conceptual_error", or "none".
    """
    onto = get_ontology(ONTO_PATH).load()
    suffix = str(uuid.uuid4()).replace("-", "_")  # unique suffix

    try:
        # Create measurements
        bm = onto.Measurement(f"BaseValue_{suffix}")
        bm.hasValue = [float(base_val)]

        hm = onto.Measurement(f"HeightValue_{suffix}")
        hm.hasValue = [float(height_val)]

        # Create base and height and link
        b = onto.Base(f"Base_{suffix}")
        b.hasMeasurement = [bm]

        h = onto.Height(f"Height_{suffix}")
        h.hasMeasurement = [hm]

        # Optionally set a boolean flag if your ontology has it (example)
        # If you added isPerpMarked data property, you could set:
        # try:
        #     h.isPerpMarked = [bool(mark_perp)]
        # except Exception:
        #     pass  # property may not exist; conceptual error may be handled in UI

        # Triangle and areacalc
        tri = onto.Triangle(f"Triangle_{suffix}")
        tri.hasBase = [b]
        tri.hasHeight = [h]

        ac = onto.AreaCalculation(f"AreaCalc_{suffix}")
        ac.calculatedArea = [float(area_val)]
        tri.requiresComponent = [ac]

        # Run the Pellet-based reasoner via Owlready2
        # This will execute SWRL built-ins defined in the ontology
        try:
            print("\n-> Running sync_reasoner_pellet() (this may spawn Java/Pellet — watch console)...")
            sync_reasoner_pellet(infer_property_values=True)
        except Exception as e:
            print("! Reasoner (Pellet) failed or not available. Falling back to arithmetic check.")
            traceback.print_exc()
            # cleanup then fallback
            destroy_entity(ac); destroy_entity(tri)
            destroy_entity(b); destroy_entity(h)
            destroy_entity(bm); destroy_entity(hm)
            # fallback: pure python arithmetic check
            correct_area = 0.5 * float(base_val) * float(height_val)
            if abs(correct_area - float(area_val)) <= 0.01:
                return "correct"
            else:
                return "procedural_error"

        # Inspect inferred types on the AreaCalculation individual
        inferred = [cls.name for cls in ac.is_a]

        # Cleanup temporary individuals
        destroy_entity(ac)
        destroy_entity(tri)
        destroy_entity(b)
        destroy_entity(h)
        destroy_entity(bm)
        destroy_entity(hm)

        # Interpret inference
        if "CorrectSolution" in inferred:
            return "correct"
        if "ProceduralError" in inferred:
            return "procedural_error"

        # If neither class inferred, return none
        return "none"

    except Exception as ex:
        print("Exception during test:")
        traceback.print_exc()
        # best-effort cleanup
        try:
            destroy_entity(ac)
            destroy_entity(tri)
            destroy_entity(b)
            destroy_entity(h)
            destroy_entity(bm)
            destroy_entity(hm)
        except:
            pass
        return "error"


def main():
    print("=== Ontology Reasoning Tests ===")

    # Test 1: correct case
    result1 = run_attempt_test(10, 6, 30, mark_perp=True)
    print("Test 1 (Correct): expected 'correct' -> got:", result1)

    # Test 2: procedural error (wrong area)
    result2 = run_attempt_test(10, 6, 25, mark_perp=True)
    print("Test 2 (Procedural error): expected 'procedural_error' -> got:", result2)

    # Test 3: conceptual error simulation
    # NOTE: conceptual (non-perpendicular) is handled by UI flag in many designs.
    # If you've encoded a data property and SWRL rule detecting non-perp, you can set it here.
    # For this test we simulate by checking behavior when area submitted equals correct area but we want to assert conceptual flag.
    # If your ontology handles an isPerpMarked property, adjust the code above to set it.
    # Here we run a normal correct numeric input but user marks non-perp (handled by UI normally).
    result3 = run_attempt_test(3, 4, 6, mark_perp=False)
    print("Test 3 (Conceptual simulation): expected 'none' or handled by UI -> got:", result3)

    print("\nIf Pellet reasoner ran, you should see evidence in the console.")
    print("If tests report 'none', check SWRL rules and class names (CorrectSolution / ProceduralError).")
    print("If tests fallback to arithmetic, ensure Pellet is installed/available or rely on fallback logic.")

if __name__ == "__main__":
    main()
