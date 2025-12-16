from triangle_tutor import TriangleTutor

# Create tutor instance (this loads the ontology automatically)
tutor = TriangleTutor()

# Run tutor internal test method if you have one (optional)
# tutor.run_test()  # Uncomment if needed

# Access the ontology through the tutor object
onto = tutor.onto

# Print results of reasoning
print("Correct Solutions:", list(onto.CorrectSolution.instances()))
print("Procedural Errors:", list(onto.ProceduralError.instances()))
print("Ontology loaded from:", onto.base_iri)
print("Test completed successfully.")
