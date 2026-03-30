def arithmetic_arranger(problems, show_answers=False):
    """
    Arranges arithmetic problems vertically and side-by-side.
    Optional second argument (True) displays answers.
    """
    # Rule: Too many problems
    if len(problems) > 5:
        return 'Error: Too many problems.'

    first_line = []
    second_line = []
    dashes = []
    results = []

    for problem in problems:
        # Split and validate format
        parts = problem.split()
        if len(parts) != 3:
            return 'Error: Invalid problem format.'
        
        op1, operator, op2 = parts

        # Rule: Operator check
        if operator not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."
        
        # Rule: Digits check
        if not (op1.isdigit() and op2.isdigit()):
            return 'Error: Numbers must only contain digits.'
        
        # Rule: Max 4 digits
        if len(op1) > 4 or len(op2) > 4:
            return 'Error: Numbers cannot be more than four digits.'

        # Calculate result
        if operator == '+':
            result = str(int(op1) + int(op2))
        else:
            result = str(int(op1) - int(op2))

        # Formatting
        width = max(len(op1), len(op2)) + 2
        top = op1.rjust(width)
        bottom = operator + " " + op2.rjust(width - 2)
        dash = '-' * width
        res = result.rjust(width)

        first_line.append(top)
        second_line.append(bottom)
        dashes.append(dash)
        results.append(res)

    # Combine lines with 4 spaces between problems
    arranged_problems = "    ".join(first_line) + "\n" + \
                        "    ".join(second_line) + "\n" + \
                        "    ".join(dashes)
    
    # Add answers if requested
    if show_answers:
        arranged_problems += "\n" + "    ".join(results)

    return arranged_problems

# Example Usage
if __name__ == "__main__":
    print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"]))
    print("\n")
    print(arithmetic_arranger(["32 + 8", "1 - 3801", "9999 + 9999", "523 - 49"], True))
