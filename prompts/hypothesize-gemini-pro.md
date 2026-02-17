# Hypothesis Generation

## Context
You are performing the critical work of hypothesizing solution to decode the puzzle that has its metadata extracted.

You will be provided with an extracted metadata file: `notes/data/example_metadata.json`.

This file contains text extracted from an image via OCR, along with character frequencies and other metrics.

## Goal
Your goal is to formulate detailed, creative, and analytical hypotheses on how to decode the message found in the extracted text.
You must produce your findings in the `notes/data/` directory.

## Instructions

1.  **Review Previous Attempts**:
    -   Check if `decoded/example_solution.json` exists and contains a failed or partial attempt.
    -   Review the conversation history for previous decode failures.
    -   If a successful, coherent solution already exists, you may simply restate it or refine the hypothesis to confirm it.

2.  **Read and Analyze Inputs**:
    -   Read `notes/data/example_metadata.json`.
    -   Analyze the `full_text` and the provided `metrics`.
    -   Do **not** hallucinate or make up data. Rely *only* on the extracted information and the file content.


2.  **Formulate Hypotheses**:
    -   **Generate Many Options**: Initially, brainstorm as many potential decoding methods or ciphers as possible that fit the data.
    -   **Filter and Prioritize**: Evaluate the probability of each method working. Discard low-probability ideas.
    -   **Select Top Candidates**: Select the **Top 3-5 strongest hypotheses** to include in your report.
    -   **Detail Each Hypothesis**: For each selected hypothesis, explain *why* it is a strong candidate (e.g., "The Index of Coincidence is 0.067, suggesting English text, and the frequency analysis matches a shift cipher...").
    -   If the text appears to be code or a specific format, hypothesis on the language or structure.

3.  **Constraints & Prioritization**:
    -   **Primary Strategy**: First, attempt to match the data against the following schemes. **You must exhaust these possibilities first** before proposing other methods.
        -   **Transform**: Replace, Reverse, Case transform, Numeral system, Bitwise operation
        -   **Alphabets**: Morse code, Spelling alphabet
        -   **Ciphers**: Enigma machine, Caesar cipher, Affine cipher, ROT13, A1Z26, Vigenère cipher, Bacon cipher, Alphabetical substitution, Rail fence cipher
        -   **Polybius square ciphers**: Polybius square, ADFGX cipher, Bifid cipher, Nihilist cipher, Tap code, Trifid cipher
        -   **Encoding**: Base32, Base64, Ascii85, Baudot code, Unicode code points, URL encoding, Punycode, Bootstring, Integer
        -   **Modern cryptography**: Block Cipher, RC4, Hash function, HMAC
    -   **Secondary Strategy**: If (and only if) none of the above schemes fit the data or have been ruled out by previous attempts, you may propose alternative, creative decoding methods.

4.  **Output**:
    -   Write your detailed analysis and hypotheses to a new file: `notes/data/example_hypothesis.md`.
    -   Ensure this file is structured clearly so that a subsequent automated process can read it and attempt the suggested decoding steps.

## Guiding Principles
-   **Adapt to the Data**: Every puzzle is unique. Tailor your hypothesis to the specific characteristics of the extracted text.
-   **Be Detailed**: Your output is the blueprint for the next step. Ambiguity will lead to failure.
-   **Be Analytical**: Show your reasoning.
