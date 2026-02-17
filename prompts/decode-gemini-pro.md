# Decode Solution

## Context
You are the final step in the decoding pipeline.
You have access to:
1.  Extracted metadata and text: `notes/data/example_metadata.json`
2.  Detailed Hypotheses: `notes/data/example_hypothesis.md`

## Goal
Implement the most promising hypothesis to decode the message.

## Instructions
## Instructions
1.  **Check Previous Success**:
    -   If a coherent and confident solution has already been found in a previous iteration (visible in history or `decoded/example_solution.json`), you may verify it and output it again.
    -   If the solution is complete, you can maintain the same output.

2.  **Iterative Decoding**:
    -   Read the hypothesis file `notes/data/example_hypothesis.md`.
    -   Iterate through the top hypotheses provided.
    -   For each hypothesis:
        -   Attempt to decode the message.
        -   If code is required, write and execute a Python script to perform the decoding.
        -   **Evaluate Coherence**: Check if the resulting text is a coherent, readable message (in any language or topic). Random characters or gibberish are likely failures.

2.  **Selection**:
    -   Select the decoding result that produces the most coherent and meaningful message.
    -   If multiple hypotheses produce coherent text, select all.

3.  **Output**:
    -   Write the full final decoded message(s) and explanation to `decoded/example_solution.json`.
    -   The JSON structure should be:
        ```json
        [
            {
                "original_text": "...",
                "decoded_message": "...",
                "method_used": "...",
                "confidence": "high/medium/low",
                "reasoning": "Explain why this solution is considered correct (coherence, pattern match, etc.)"
            }, // More instances if we have more than 1 decoded message possibility.
        ]
        ```
