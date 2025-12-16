===========================================
Triangle Area Intelligent Tutoring System
README for Marker
===========================================

1. Overview
This submission contains a fully functional prototype of an Intelligent Tutoring
System (ITS) for teaching the area of a triangle. It uses an OWL ontology,
SWRL rules, Python logic, and a modern GUI.

2. How to Run the System
Step 1: Install dependencies
   pip install owlready2
   pip install customtkinter

Step 2: Navigate to:
   TriangleArea_ITS/src/

Step 3: Run the tutor:
   python run_tutor_ui.py

3. System Requirements
- Python 3.10 or newer
- Java installed (for reasoner)
- Protégé 5.6+ (optional for ontology viewing)

4. Ontology Reasoning Notes
Due to known limitations in the HermiT reasoner, SWRL rules containing
arithmetic built-ins cannot be executed inside Protégé. The ITS executes SWRL 
rules using Owlready2’s internal SWRL engine, which supports these built-ins.

5. Folder Structure
/ontology     - OWL ontology (with and without rules)
/src          - Python tutoring system
/ui           - UI screenshots and notes
/docs         - Coursework report and this README

6. What to Mark
- Functioning ITS
- Ontology design (in Protégé)
- SWRL rules in ontology
- Reasoning pipeline
- Modern GUI
- Documentation

Thank you.
