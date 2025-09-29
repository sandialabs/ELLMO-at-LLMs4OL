# Default prompt
PROMPT1 = """
Extract specific technical terms and standardized vocabulary from the following text. Focus on:

- Exact grammatical categories and classifications
- Specific linguistic terms and nomenclature  
- Technical register and terminology types
- Precise morphological and syntactic categories
- Standardized forms and variants
- Specialized domain vocabulary

Extract terms as they appear in the text, maintaining their specific form and granularity.

Text: {text}

Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

# More detailed instructions
PROMPT2 = """
You are a term extraction specialist. Your job is to identify individual terms (words and basic phrases) that name specific things, concepts, or entities in the provided text.
EXTRACT ONLY:

- Individual nouns that name concrete or abstract things
- Simple noun phrases (2-3 words max) that name a single entity or concept
- Proper nouns (names of specific people, places, organizations, products)
- Technical vocabulary words

DO NOT EXTRACT:

- Relationships between terms (like "customer has account")
- Action phrases or verb phrases
- Descriptive phrases that explain how things work
- Complex sentences or clauses
- Types or categories (focus on the specific terms, not their classifications)

EXAMPLES OF WHAT TO EXTRACT:

- "database" (not "database management" or "how databases work")
- "customer" (not "customer relationship" or "customer satisfaction")
- "python" (the programming language name)
- "neural network" (a specific technical term)

EXAMPLES OF WHAT NOT TO EXTRACT:

- "manages databases" (this is a relationship/action)
- "high performance" (this is a description)
- "consists of multiple components" (this is a relationship)

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.

TEXT: 
{text}
"""

PROMPT2_B = """
You are extracting terms from linguistics and scholarly communication texts. Focus on capturing domain-specific terminology that may appear deceptively simple but has technical significance.

ADDITIONAL EXTRACTION PATTERNS:

1. Simple Words as Linguistic Objects
2. Technical Adjectives and Property Descriptors
3. Compound Technical Terms
4. Specialized Subcategories
5. Voice & Grammatical Features
6. Technical Property Values

KEY PRINCIPLES:
- Don't dismiss simple words - they may be technical terms in linguistics
- Extract compound terms exactly as formatted (preserving spaces, hyphens, underscores)
- Include basic adjectives that could describe linguistic properties
- Capture fine-grained subcategories and specialized classifications
- Look for seemingly simple words that function as technical vocabulary

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.

TEXT:
{text}
"""

# PROMPT2_B = """
# You are extracting terms from linguistics and scholarly communication texts. Focus on capturing domain-specific terminology that may appear deceptively simple but has technical significance.

# ADDITIONAL EXTRACTION PATTERNS:

# 1. Simple Words as Linguistic Objects:
# - Basic response words when they function as objects of linguistic study
# - Short common words that linguists analyze as grammatical elements
# - Simple words that represent linguistic categories or phenomena

# 2. Technical Adjectives and Property Descriptors:
# - Simple adjectives that describe grammatical or linguistic properties
# - Basic descriptors that have specialized meanings in linguistic contexts
# - Words describing states, properties, or characteristics of linguistic elements

# 3. Compound Technical Terms:
# - Multi-word terms connected by underscores, hyphens, or spaces
# - Terms combining basic words with technical modifiers
# - Compound expressions that form single linguistic concepts
# - Register-related multi-word terms

# 4. Specialized Subcategories:
# - Detailed subtypes of major grammatical categories (pronouns, articles, adverbs, numerals)
# - More specific classifications within broad linguistic categories
# - Fine-grained distinctions in grammatical elements

# 5. Voice & Grammatical Features:
# - Terms describing how actions relate to subjects and objects
# - Words indicating grammatical relationships and functions
# - Property values that describe linguistic characteristics

# 6. Technical Property Values:
# - Simple words that describe grammatical properties or states
# - Basic terms that classify linguistic elements
# - Descriptors that indicate specific linguistic features

# KEY PRINCIPLES:
# - Don't dismiss simple words - they may be technical terms in linguistics
# - Extract compound terms exactly as formatted (preserving spaces, hyphens, underscores)
# - Include basic adjectives that could describe linguistic properties
# - Capture fine-grained subcategories and specialized classifications
# - Look for seemingly simple words that function as technical vocabulary

# FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.

# TEXT:
# {text}
# """

PROMPT2_C = """
You are a linguistic terminology expert.
Your task is to remove redundant or nearly identical terms. This includes synonyms of the term.

normalize these terms:
{terms1}
{terms2}
{terms3}
{terms4}
{terms5}
{terms6}

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

# Prompt 1 + domain description
PROMPT3 = """
Extract specific technical terms and standardized vocabulary from the following text within the context of the domain description.

Domain Context: {domain_description}

Focus on extracting:
- Exact grammatical categories and classifications
- Specific linguistic terms and nomenclature used in this domain
- Technical register and terminology types
- Precise morphological and syntactic categories
- Standardized forms and variants specific to this field
- Specialized domain vocabulary that aligns with the domain context above

Consider the domain characteristics when identifying terms - prioritize vocabulary that fits within the scope, concepts, and terminology patterns typical of the domain.

Text: {text}

Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

# Output as many terms as possible
PROMPT4 = """
Extract ALL technical terms, vocabulary, and specialized language from this text. Be extremely comprehensive and inclusive. Extract:

GRAMMATICAL TERMS:
- All case names (nominative, accusative, dative, genitive, etc.)
- All voice types (active, passive, middle, etc.)
- All tense/aspect terms (present, past, future, perfect, etc.)
- All mood terms (indicative, subjunctive, imperative, etc.)
- All number terms (singular, plural, dual, trial, etc.)

LINGUISTIC PROPERTIES:
- Animacy terms (animate, inanimate, other animacy)
- Definiteness (definite, indefinite, bound, etc.)
- Finiteness (finite, non-finite, etc.)
- Register types (formal, informal, technical, slang, etc.)

MORPHOLOGICAL TERMS:
- All word classes (noun, verb, adjective, etc.)
- All subcategories (common noun, proper noun, etc.)
- All particles and determiners
- All compound types

TECHNICAL VOCABULARY:
- Domain-specific terminology
- Standardized classifications
- Technical categories and subcategories
- Abbreviations and acronyms

SIMPLE RESPONSES & BASIC TERMS:
- Yes/no responses
- Basic temporal terms
- Simple classificatory terms
- All article types

Extract even borderline cases - err on the side of inclusion.

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.

Text: {text}
"""

# Prompt 2 + send in all text at once + examples
PROMPT5 = """
# Chain of Thought Term Extraction Prompt

You are a term extraction specialist. Your job is to identify individual terms (words and basic phrases) that name specific things, concepts, or entities in the provided text.

## Step-by-Step Process:

**Step 1: Read and understand the text**
- Identify the domain/subject area
- Note the main concepts being discussed

**Step 2: Scan for target terms**
- Look for individual nouns naming concrete or abstract things
- Identify simple noun phrases (2-3 words max) that name a single entity/concept
- Find proper nouns (names of specific people, places, organizations, products)
- Spot technical vocabulary words

**Step 3: Apply exclusion criteria**
- Skip relationships between terms (like "customer has account")
- Avoid action phrases or verb phrases
- Exclude descriptive phrases explaining how things work
- Ignore complex sentences or clauses
- Don't extract general types/categories - focus on specific terms

**Step 4: Verify and format**
- Ensure all terms are in singular form
- Check that each term names a specific entity or concept
- Format as one term per line

## Examples:

### Example 1:
**Text:** "In linguistics, certain words or particles are classified based on their properties or behaviors. Specifically, the terms \"yes\", \"no\", and \"bound\" are all categorized as examples of \"cliticness\". Cliticness refers to the property of being a clitic, which is a word or phrase that is grammatically bound to a neighboring word or phrase."

**Step 1 - Understanding:** This text is about linguistics, specifically discussing cliticness and examples of clitics.

**Step 2 - Scanning for terms:**
- "linguistics" - field of study ✓
- "word" - linguistic unit ✓  
- "particle" - linguistic unit ✓
- "yes" - specific example ✓
- "no" - specific example ✓
- "bound" - specific example ✓
- "cliticness" - linguistic property ✓
- "clitic" - linguistic concept ✓
- "phrase" - linguistic unit ✓

**Step 3 - Applying exclusions:**
- "are classified based on" - relationship/action ✗
- "grammatically bound to" - relationship ✗
- "properties or behaviors" - too descriptive ✗

**Step 4 - Final terms:**
```plaintext
linguistic
word
particle
yes
no
bound
cliticness
clitic
phrase
```

### Example 2:
**Text:** "The concept of dating has evolved over time, encompassing various forms and descriptions. Two adjectives often associated with dating are \"modern\" and \"old\". Modern dating refers to the contemporary practices and norms of courtship, often influenced by technology and changing social roles."

**Step 1 - Understanding:** This text discusses different types of dating practices across time periods.

**Step 2 - Scanning for terms:**
- "dating" - social concept ✓
- "modern" - temporal descriptor ✓
- "old" - temporal descriptor ✓  
- "courtship" - social concept ✓
- "technology" - general concept ✓
- "role" - social concept ✓

**Step 3 - Applying exclusions:**
- "has evolved over time" - process description ✗
- "influenced by technology" - relationship ✗
- "contemporary practices and norms" - too descriptive ✗

**Step 4 - Final terms:**
```plaintext
dating
modern
old
courtship
technology
role
```

### Example 3:
**Text:** "In the realm of linguistic information, various parts of speech are identified. Adjective-i, irreflexive personal pronoun, adposition, and numeral are all categorized as parts of speech."

**Step 1 - Understanding:** This is about parts of speech classification in linguistics.

**Step 2 - Scanning for terms:**
- "linguistic" - field descriptor ✓
- "adjective-i" - specific part of speech ✓
- "pronoun" - part of speech ✓  
- "adposition" - part of speech ✓
- "numeral" - part of speech ✓

**Step 3 - Applying exclusions:**
- "are identified" - action ✗
- "irreflexive personal" - descriptive modifier of pronoun ✗
- "parts of speech" - general category ✗

**Step 4 - Final terms:**
```plaintext
linguistic
adjective-i
pronoun
adposition
numeral
```

## Key Guidelines:
- **EXTRACT:** database, customer, python, neural network
- **DON'T EXTRACT:** manages databases, high performance, consists of multiple components
- **Format:** One term per line, singular form, no additional formatting

---

Now apply this process to the following text:

**TEXT:**
```plaintext
{text}
```
"""

PROMPT6 = """
Your task is to extract all the terms from the following text that are in syndetic coordination.

Formal definition of syndetic coordination: Syndetic coordination is a type of coordinate construction in which two or more syntactically equivalent elements (coordinates/conjuncts) are linked together using one or more coordinating conjunctions (such as "and," "or," "but," "nor," "yet," "so," or "for").

EXAMPLE:
Input:
"The students studied biology, chemistry, physics, and mathematics during their final semester."

Output:
biology
chemistry
physics
mathematics

TEXT:
{text}

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

PROMPT7 = """
TASK:
Extract all terms that are part of syndetic coordination from the given text.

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
2. Extract only the coordinated terms (not the conjunctions)
3. Apply grammatical category completion rules:
   - Recognize when coordinated terms appear to be incomplete linguistic categories that need completion
   - Extract the complete term as it would appear in linguistic terminology (e.g., if you see grammatical categories listed, ensure you capture the full technical term)
   - Consider the linguistic context to determine if a term needs additional specification to be complete

TEXT:
{text}

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

PROMPT8 = """
TASK:
Extract all terms that are part of syndetic coordination from the given text.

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
2. Extract only the coordinated terms (not the conjunctions)
3. Apply grammatical category completion rules:
   - **Case System Recognition**: For case names (dative, genitive, accusative, etc.), include "case" in the term (e.g., "dative case" not just "dative")
   - **Voice Completion**: For voice terms (active, passive, middle), include "voice" in the term (e.g., "active voice" not just "active")
   - **Number Specification**: For number/quantity terms that are incomplete, include the full specification (e.g., "other number" not just "other")

TEXT:
{text}

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""