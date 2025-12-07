# SIMPLE WEIGHT UNIT CONVERTER

#### Video Demo: <https://www.youtube.com/watch?v=wtTVwBf47WI>
#### Description:

This console application, built in Python, is a straightforward utility for converting weights between **Kilograms (kg)** and **Pounds (lb)**. The project was designed with a heavy emphasis on **modularity** and ensuring **robustness** in handling user input, making the entire codebase easily verifiable through unit testing. It satisfies all structural requirements for the CS50P final project.

---

## Project Structure and Files 📂

The project is organized into minimal, distinct files essential for functionality and documentation.

* **`project.py` (The Engine):** Contains the actual program logic, cleanly split into I/O handling and pure computational functions.
* **`test_project.py` (The Validator):** Houses the verification code run by `pytest`.
* **`requirements.txt`:** Lists necessary dependencies (only `pytest` for running the validator).
* **`README.md`:** This document, explaining the project's purpose and design.

### Inside `project.py` (Core Logic Breakdown)

The file's structure reflects a "separation of concerns" philosophy:

* **`main()`:** This is the top-level orchestrator. Its job is minimal: call the input handler (`get_input()`), determine the direction of conversion, call the appropriate conversion function (`kg_to_lb` or `lb_to_kg`), and print the result. It doesn't handle validation or math itself.
* **`kg_to_lb(kg)` and `lb_to_kg(lb)`:** These are the **pure functions**. They exclusively handle the math using the conversion factors ($1 \text{ kg} \approx 2.20462 \text{ lb}$).
    * **Crucial Design Point:** I chose to include a check for non-positive values (`kg <= 0` or `lb <= 0`) right inside these functions, forcing them to return `0.0`. This provides a **defensive layer**, ensuring that even if validation elsewhere fails, the conversion function itself cannot produce a negative or nonsensical result based on physical reality. All outputs are rounded to two decimal places for typical precision.
* **`get_input()`:** This function is a dedicated I/O gatekeeper. It uses `while True` loops with `try-except` blocks to repeatedly prompt the user until both a valid, positive, numerical weight value and an acceptable unit ('kg' or 'lb') are provided.

---

## Testing Strategy 🧪

### Inside `test_project.py`

The testing approach was focused on maximizing the utility of `pytest` by targeting the most critical, predictable parts of the code: the pure conversion functions.

* **Why Not Test `get_input()`?** Functions requiring interactive user input (`input()`) are notoriously complex to test efficiently in standard unit testing. Therefore, the strategic decision was made to focus the tests entirely on the mathematical functions (`kg_to_lb` and `lb_to_kg`).
* **Test Coverage:** I implemented three required tests to cover the core logic:
    1.  **`test_kg_to_lb_positive`:** Verifies standard, expected conversions (e.g., $10 \text{ kg} \to 22.05 \text{ lb}$).
    2.  **`test_kg_to_lb_zero_or_negative`:** **Edge Case Testing.** Confirms that inputs of zero or negative numbers correctly result in $0.0$.
    3.  **`test_lb_to_kg_positive`:** Verifies standard conversions in the opposite direction.

This test structure confirms the reliability of the core mathematical engine for both standard use and edge scenarios.

---

## Design Rationale 🧠

The entire structure hinges on the **testability** principle. By strictly separating I/O into `get_input()` and computation into `kg_to_lb`/`lb_to_kg`, I ensured that the critical logic could be tested independently of user interaction. This makes the code robust; any future changes to input styling (e.g., switching from console input to a GUI) would require zero changes to the core conversion functions or their tests. The redundancy of checking for non-positive values in both `get_input()` and the conversion functions is an intentional safety measure ("defensive programming") that prevents faulty data from ever reaching the conversion output.
