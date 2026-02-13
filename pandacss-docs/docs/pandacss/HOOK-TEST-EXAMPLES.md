# PandaCSS Hook - Test Examples

## Example 1: Recipe Question (Should Trigger)

**User Input:**
```
How do I create a button recipe with variants in Panda CSS?
```

**Hook Detection:** ✅ Triggers (keywords: "panda", "recipe")

**Injected Context:**
```
MANDATORY PANDA CSS DOCUMENTATION CHECK:

Before answering or taking ANY action on Panda CSS related work, you MUST:
1. Check local documentation first...
2. Search strategy...
3. Never rely on memory alone...
```

**Expected Agent Behavior:**
1. Read `docs/pandacss/README.md`
2. Navigate to `docs/pandacss/concepts/recipes.md`
3. Search for variant examples
4. Provide answer based on documentation

---

## Example 2: Styling Question (Should Trigger)

**User Input:**
```
What's the css() function syntax in styled-system?
```

**Hook Detection:** ✅ Triggers (keywords: "css()", "styled-system")

**Expected Agent Behavior:**
1. Glob search: `glob('docs/pandacss/**/css*.md')`
2. Read: `docs/pandacss/concepts/writing-styles.md`
3. Read: `docs/pandacss/concepts/the-css-function.md`
4. Provide syntax with examples

---

## Example 3: Configuration Question (Should Trigger)

**User Input:**
```
How do I configure panda.config.ts with custom tokens?
```

**Hook Detection:** ✅ Triggers (keywords: "panda.config", "token")

**Expected Agent Behavior:**
1. Read: `docs/pandacss/README.md` → navigate to reference
2. Read: `docs/pandacss/reference/configuring-panda.md`
3. Read: `docs/pandacss/theming/tokens.md`
4. Provide configuration example

---

## Example 4: Pattern Question (Should Trigger)

**User Input:**
```
Show me how to use the stack pattern in @pandacss
```

**Hook Detection:** ✅ Triggers (keywords: "@pandacss", "pattern")

**Expected Agent Behavior:**
1. Glob: `glob('docs/pandacss/concepts/*pattern*.md')`
2. Read: `docs/pandacss/concepts/patterns.md`
3. Search: `grep('stack', 'docs/pandacss/concepts/**')`
4. Provide stack pattern examples

---

## Example 5: Recipe Variant (Should Trigger)

**User Input:**
```
I need to use cva for component variants
```

**Hook Detection:** ✅ Triggers (keyword: "cva")

**Expected Agent Behavior:**
1. Read: `docs/pandacss/concepts/recipes.md`
2. Read: `docs/pandacss/concepts/atomic-recipe-or-cva.md`
3. Provide cva examples and best practices

---

## Example 6: React Question (Should NOT Trigger)

**User Input:**
```
How do I use useState hook in React?
```

**Hook Detection:** ❌ Does NOT trigger (no Panda keywords)

**Agent Behavior:**
- Normal response without documentation check
- No injected context

---

## Example 7: General CSS (Should NOT Trigger)

**User Input:**
```
What's the difference between flexbox and grid?
```

**Hook Detection:** ❌ Does NOT trigger (no Panda keywords)

**Agent Behavior:**
- Normal response
- No documentation mandate

---

## Example 8: Installation (Should Trigger)

**User Input:**
```
How do I install PandaCSS in Next.js?
```

**Hook Detection:** ✅ Triggers (keyword: "pandacss")

**Expected Agent Behavior:**
1. Read: `docs/pandacss/README.md`
2. Navigate: Installation section
3. Read: `docs/pandacss/installation/using-nextjs.md`
4. Provide step-by-step installation

---

## Example 9: Migration (Should Trigger)

**User Input:**
```
Migrating from styled-components to Panda
```

**Hook Detection:** ✅ Triggers (keyword: "panda")

**Expected Agent Behavior:**
1. Read: `docs/pandacss/migration/migrating-from-styled-components.md`
2. Provide migration guide
3. Reference related concepts

---

## Example 10: Complex Workflow (Should Trigger)

**User Input:**
```
I want to create a design system with panda recipes, semantic tokens, and custom patterns
```

**Hook Detection:** ✅ Triggers (keywords: "panda", "recipe", "token", "pattern")

**Expected Agent Behavior:**
1. Read: `docs/pandacss/README.md`
2. Read multiple files:
   - `docs/pandacss/concepts/recipes.md`
   - `docs/pandacss/theming/semantic-tokens.md`
   - `docs/pandacss/customization/customizing-patterns.md`
   - `docs/pandacss/guides/using-panda-in-a-component-library.md`
3. Synthesize comprehensive answer

---

## Verification Commands

Test the hook detection manually:

```bash
# Test Panda-related (should output context)
echo "How do I use panda css recipes?" | python3 ~/.claude/scripts/panda-docs-reminder.py | jq -r '.hookSpecificOutput.additionalContext' | head -20

# Test non-Panda (should output empty)
echo "How do I use React hooks?" | python3 ~/.claude/scripts/panda-docs-reminder.py | jq .

# Test with defineRecipe
echo "I need to use defineRecipe" | python3 ~/.claude/scripts/panda-docs-reminder.py | jq -r '.hookSpecificOutput.hookEventName'

# Test with css()
echo "What does css() do?" | python3 ~/.claude/scripts/panda-docs-reminder.py | jq -r '.hookSpecificOutput.hookEventName'
```

---

## Expected Outcomes

### When Hook Triggers ✅

1. Agent receives mandatory context message
2. Agent checks documentation BEFORE responding
3. Agent uses Read/Glob/Grep tools to search `docs/pandacss/`
4. Agent provides accurate, up-to-date answers
5. Agent cites specific documentation files

### When Hook Doesn't Trigger ❌

1. No injected context
2. Agent responds normally
3. No documentation check required
4. Standard knowledge base response

---

## Performance Impact

- **Execution time**: ~5ms (Python script + regex matching)
- **Memory overhead**: Negligible
- **False positives**: Rare (keywords are specific to Panda)
- **False negatives**: Minimal (comprehensive keyword list)

---

**Purpose**: Demonstrate hook behavior across different scenarios  
**Usage**: Reference when testing or debugging the hook
