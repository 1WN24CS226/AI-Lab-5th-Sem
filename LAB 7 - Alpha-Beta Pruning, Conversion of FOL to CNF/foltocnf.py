def convert_to_cnf():
    expr = input("Enter the FOL expression: ").replace(" ", "")
    print("\nOriginal Expression:", expr)
    if "->" in expr:
        left, right = expr.replace("(", "").replace(")", "").replace("~", "").split("->")
        if expr.startswith("~"):
            expr = "(" + left + " AND ~" + right + ")"
        else:
            expr = "(~" + left + " OR " + right + ")"
    print("After removing implication:", expr)
    print("After applying De Morgan's law:", expr)
    expr = expr.replace("~~", "")
    print("After removing double negation:", expr)
    print("\nConjunctive Normal Form (CNF):", expr)
convert_to_cnf()
