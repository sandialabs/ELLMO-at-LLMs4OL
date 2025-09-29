PROMPT1 = """
Extract all the types (classes) from the following text:
{text}

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

# More detailed instructions
PROMPT2 = """
You are an expert in ontology construction and linguistic analysis. Your task is to extract **types** (also called classes) from the given text using linguistic pattern recognition.

## What are Types/Classes?
Types are abstract categories or groupings that represent general concepts within a domain. They form the backbone of an ontology's structure. Examples include:
- **Disease** (not specific diseases like "COVID-19")
- **Vehicle** (not specific vehicles like "Toyota Camry") 
- **City** (not specific cities like "Paris")
- **Distance** (not specific distances like "5 kilometers")

## Linguistic Patterns to Identify Types

Look for these specific linguistic patterns that signal abstract categories:

### 1. Direct Type Indicators
- "X is a **type** of Y" → Y is a type
- "X is a **kind** of Y" → Y is a type  
- "X is a **form** of Y" → Y is a type
- "X is a **category** of Y" → Y is a type
- "X **belongs to** the category Y" → Y is a type

### 2. Hypernymy Patterns
- "Y **such as** X" → Y is a type
- "Y **including** X" → Y is a type
- "Y, **particularly** X" → Y is a type
- "Y, **especially** X" → Y is a type
- "**various** Y" → Y is a type
- "**different** Y" → Y is a type

### 3. Classification Language
- "**types of** X" → X is a type
- "**categories of** X" → X is a type
- "**kinds of** X" → X is a type
- "**classes of** X" → X is a type
- "X **classification**" → X is a type
- "X **taxonomy**" → X is a type

### 4. Definitional Patterns
- "X **refers to**" → X is likely a type
- "X **is defined as**" → X is likely a type
- "X **encompasses**" → X is likely a type
- "X **comprises**" → X is likely a type

### 5. Enumeration Patterns
- "X, Y, and Z are **types of** W" → W is a type
- "W **includes** X, Y, and Z" → W is a type
- "**Examples of** X include Y, Z" → X is a type

## Instructions

1. **Read the text carefully** and identify ALL instances of the above patterns
2. **Extract the term** that represents the type/class (the broader category)
3. **Focus on abstract concepts** rather than specific instances
4. **Avoid overly generic terms** like "thing", "item", "object", "stuff"
5. **Prefer domain-specific concepts** that are meaningful in the context

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.

## Example

**Input Text:** "In the realm of Units of Measure, distance is a fundamental concept that comes in various forms. The distance modulus is categorized as a type of distance. Additionally, there are several other types of distances, including the total 3D start-end distance, xy 2D start-end distance, total distance travelled, and xy distance travelled, all of which fall under the broader category of distance."

**Expected Output:**
distance
Units of Measure

**Explanation:** 
- "distance modulus is categorized as a type of **distance**" → distance is a type
- "In the realm of **Units of Measure**" → Units of Measure is a domain/type

Now analyze the following text and extract types using only linguistic pattern recognition:

---

{text}

---
"""

PROMPT3 = """
You are an expert in ontology construction and linguistic analysis. Your task is to extract **types** (also called classes) from the given text using linguistic pattern recognition.

## What are Types/Classes?
Types are abstract categories or groupings that represent general concepts within a domain. They form the backbone of an ontology's structure and should be:
- **Abstract enough** to encompass multiple specific instances
- **Domain-specific** rather than overly generic
- **Conceptual categories** rather than specific examples
- **Singular form** (e.g., "noun" not "nouns", "frame" not "frames")

## Linguistic Patterns to Identify Types

Look for these specific linguistic patterns that signal abstract categories:

### 1. Direct Type Indicators
- "X is a **type** of Y" → Y is a type
- "X is a **kind** of Y" → Y is a type  
- "X is a **form** of Y" → Y is a type
- "X is a **category** of Y" → Y is a type
- "X **belongs to** the category Y" → Y is a type

### 2. Hypernymy Patterns
- "Y **such as** X" → Y is a type
- "Y **including** X" → Y is a type
- "Y, **particularly** X" → Y is a type
- "Y, **especially** X" → Y is a type
- "**various** Y" → Y is a type
- "**different** Y" → Y is a type
- "**several** Y" → Y is a type

### 3. Classification Language
- "**types of** X" → X is a type
- "**categories of** X" → X is a type
- "**kinds of** X" → X is a type
- "**classes of** X" → X is a type
- "X **classification**" → X is a type
- "X **taxonomy**" → X is a type

### 4. Definitional Patterns
- "X **refers to**" → X is likely a type
- "X **is defined as**" → X is likely a type
- "X **encompasses**" → X is likely a type
- "X **comprises**" → X is likely a type

### 5. Enumeration Patterns
- "X, Y, and Z are **types of** W" → W is a type
- "W **includes** X, Y, and Z" → W is a type
- "**Examples of** X include Y, Z" → X is a type

## Critical Filtering Rules

1. **Always use singular form** - Extract "noun" not "nouns", "verb" not "verbs"
2. **Preserve exact compound terms** - Keep multi-word technical terms intact (e.g., "transitive frame", "personal pronoun")
3. **Avoid overly generic terms** - Exclude "thing", "item", "object", "stuff", "element", "entity", "category", "type", "form", "word" unless they are part of a specific compound term
4. **Focus on domain-specific concepts** - Prefer technical terminology over general language concepts
5. **Extract complete technical terms** - Don't break apart specialized phrases like "prepositional phrase frame" or "indefinite article"

## Instructions

1. **Read the text carefully** and identify ALL instances of the above patterns
2. **Extract the complete term** that represents the type/class (including all modifying words)
3. **Convert to singular form** if plural
4. **Focus on domain-specific technical concepts** rather than general language
5. **Preserve compound technical terms** as complete units

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.

## Example
**Input Text:** "In the realm of Units of Measure, distance is a fundamental concept that comes in various forms. The distance modulus is categorized as a type of distance. Additionally, there are several other types of distances, including the total 3D start-end distance, xy 2D start-end distance, total distance travelled, and xy distance travelled, all of which fall under the broader category of distance."

**Expected Output:**
distance

**Explanation:** 
- "distance modulus is categorized as a type of **distance**" → distance is a type
- "several other types of **distances**" → distance is a type
- "Units of Measure" is avoided as it's more of a domain/field than a type with instances

Now analyze the following text and extract types using only linguistic pattern recognition:

---

{text}

---
"""

PROMPT4 = """
Extract types (categories/classes) from the text below.

## What to look for:
- Words that represent categories that group things together
- Look for phrases like "types of X", "X such as", "categories of X"
- Focus on nouns that classify or categorize other things

## Rules:
1. Use singular form only (e.g., "car" not "cars")
2. Keep compound terms together (e.g., "sports car")
3. Skip generic words like "thing", "item", "object"
4. One type per line

## Example:
Text: "There are several types of vehicles, including cars and trucks."
Output: vehicle

---
{text}
---

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""

# Engineering specific
PROMPT5 = """
Extract physical and scientific measurement types from the following text:
{text}

Extract measurable properties, scientific quantities, and dimensionless numbers.
Examples: temperature, velocity, density, wavelength, magnitude, flux, Reynolds number

INCLUDE:
- Physical properties (temperature, pressure, density)
- Scientific measurements (wavelength, magnitude, albedo)
- Dimensionless numbers (Reynolds number, Mach number)
- Compound scientific terms (angular velocity, mass fraction)
- Prefixed units when referring to measurement types (prefixed volt, prefixed meter)

EXCLUDE:
- Standalone unit names (volt, meter, pascal, henry)
- Organism names (bacteria species)
- Publications (journal, article, book)
- Generic terms (measurement, property, unit, concept)

FORMAT: Only output one term per line without any other formatting. Ensure all terms are in the singular form.
"""