PROMPT1 = """
TASK:
Extract all terms that are part of syndetic coordination AND all types (classes) from the given text.

DEFINITION:
Syndetic coordination is a coordinate construction where two or more syntactically equivalent elements are linked using coordinating conjunctions ("and," "or," "but," "nor," "yet," "so," or "for").

EXAMPLE:
**Input:** "The students studied biology, chemistry, physics, and mathematics during their final semester."
**Output:**
biology
chemistry
physics
mathematics

INSTRUCTIONS:
1. Identify all syndetic coordination patterns in the text
    - Extract only the coordinated terms (not the conjunctions)
2. Extract all types (classes) mentioned in the text
3. Extract as many types and terms as possible
4. Apply grammatical category completion rules:
 - **Case System Recognition**: For case names (dative, genitive, accusative, etc.), include "case" in the term (e.g., "dative case" not just "dative")
 - **Voice Completion**: For voice terms (active, passive, middle), include "voice" in the term (e.g., "active voice" not just "active")
 - **Number Specification**: For number/quantity terms that are incomplete, include the full specification (e.g., "other number" not just "other")

TEXT:
{text}

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

PROMPT2_SCHOLARLY = """
TASK:
Extract all terms (entities) AND all types (classes) from the given text.

INSTRUCTIONS:
1. Extract types and terms exactly as they appear in the document
2. Apply grammatical category completion rules:
    - **Case System Recognition**: For case names (dative, genitive, accusative, etc.), include "case" in the term (e.g., "dative case" not just "dative")
    - **Voice Completion**: For voice terms (active, passive, middle), include "voice" in the term (e.g., "active voice" not just "active")
    - **Number Specification**: For number/quantity terms that are incomplete, include the full specification (e.g., "other number" not just "other")

TEXT:
{text}

FORMAT: Output only one term or type per line with no formatting, bullets, quotes, or additional text.
"""

PROMPT2_ENGINEERING = """
TASK:
Extract all terms (entities) AND all types (classes) from the given text.

INSTRUCTIONS:
1. Extract types and terms exactly as they appear in the document
2. Apply these extraction rules:
    - Extract ALL complete noun phrases and technical terms
    - Extract ALL compound terms with hyphens, spaces, or parentheses
    - Extract ALL units of measurement (with or without prefixes)
    - Extract ALL scientific abbreviations and acronyms
    - Extract ALL numerical expressions with units
    - Extract ALL temperature scales and specialized measurements
    - Extract ALL proper nouns and technical names
    - Extract both singular and plural forms when they appear
    - Do NOT extract partial words, sentence fragments, or incomplete phrases
    - Do NOT extract generic words like "various", "different", "base", etc.
    - Focus on domain-specific technical terminology

TEXT:
{text}

FORMAT: Output only one term or type per line with no formatting, bullets, quotes, or additional text.
"""