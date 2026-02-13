# Living Documents Philosophy

This document explains the philosophy and practice of maintaining living documentation that evolves with the project.

## Core Principle

**All files in `.shopify-claude-docs/` are living documents** - they continuously evolve to reflect actual project practices, discovered patterns, and learned lessons. Documentation is never "complete" - it grows and improves alongside the codebase.

## What Makes a Document "Living"

### Always Current

- Reflects actual code patterns used in the project
- Updated when better approaches are discovered
- Contains real examples from the codebase
- Evolves with framework and tool updates

### Actively Maintained

- Updates happen during development, not as a separate task
- Fixed immediately when errors or omissions are found
- Expanded when edge cases are encountered
- Refined when confusion arises

### Truthful

- No aspirational practices that aren't actually followed
- Clear about trade-offs and limitations
- Honest about what's tested vs theoretical
- Transparent about technical debt

## When to Update Documentation

### Immediate Update Triggers

Update documentation **immediately** (not later) when you encounter these situations:

#### 1. Discovered New Pattern

**Trigger:** Found a better way to implement something

**Examples:**

- Discovered reusable component communication pattern
- Found more efficient Liquid variable handling approach
- Identified useful CSS custom property pattern
- Created helpful JavaScript utility function

**Action:** Add pattern to relevant standard with example

**File to Update:**

- Component pattern → `standards/javascript.md` or relevant component doc
- Liquid pattern → `standards/liquid.md`
- CSS pattern → `standards/css.md`

---

#### 2. Fixed Documentation Bug

**Trigger:** Documentation was unclear, incorrect, or misleading

**Examples:**

- Fixed issue caused by following docs literally
- Found documentation contradicted actual behavior
- Discovered missing prerequisite step
- Identified incorrect code example

**Action:** Clarify, correct, or expand the problematic section

**Common Issues:**

- Missing validation steps
- Incorrect filter usage examples
- Outdated API references
- Ambiguous instructions

---

#### 3. Hit Undocumented Edge Case

**Trigger:** Encountered scenario not covered in documentation

**Examples:**

- Safari-specific CSS bug requiring workaround
- Liquid filter behaving differently with certain data types
- Component ref timing issue in specific contexts
- Schema setting combination causing unexpected behavior

**Action:** Add edge case section with explanation and solution

**Format:**

```markdown
### Edge Case: [Brief Description]

**Scenario:** [When this happens]
**Issue:** [What goes wrong]
**Solution:** [How to handle it]
**Example:** [Code showing the fix]
```

---

#### 4. Learned From Error

**Trigger:** Made mistake that documentation could prevent

**Examples:**

- Forgot validation step, causing production issue
- Misunderstood instruction, wasted time debugging
- Missed accessibility requirement, failed audit
- Skipped test step, deployed broken code

**Action:** Add warning, prerequisite, or best practice note

**Markers to Use:**

- `⚠️ **Important:**` for critical gotchas
- `**Note:**` for helpful reminders
- `**Prerequisite:**` for required steps
- `❌ **Don't:**` for anti-patterns

---

#### 5. Tool or API Changes

**Trigger:** Framework, library, or API updated with new features

**Examples:**

- Shopify added new Liquid tag
- Component framework gained new capability
- Theme architecture pattern changed
- New Shopify MCP tool available

**Action:** Update relevant documentation with new features

**Consider:**

- Deprecation warnings for old patterns
- Migration guidance if breaking
- Examples using new features
- Backward compatibility notes

---

#### 6. Workflow Improvement

**Trigger:** Found more efficient way to complete a task

**Examples:**

- Better script for bulk operations
- Streamlined testing approach
- Improved debugging technique
- More effective validation method

**Action:** Update workflow documentation with improvement

**File to Update:** Relevant file in `workflows/`

---

#### 7. Common Question or Confusion

**Trigger:** Same question arises multiple times

**Examples:**

- "Why do we use this pattern?"
- "When should I use X vs Y?"
- "How do I handle Z scenario?"
- "What's the difference between A and B?"

**Action:** Add FAQ section or clarifying note

**Format:**

```markdown
## Frequently Asked Questions

**Q: [Common question]**
A: [Clear answer with example if helpful]
```

---

## How to Update Documentation

### During Development (Preferred)

1. **Encounter the trigger** (new pattern, bug, edge case, etc.)
2. **Make your code change** to implement the solution
3. **Update documentation immediately** while context is fresh
4. **Include example** from the code you just wrote
5. **Continue development** - no separate documentation phase

### Process

```
Working on feature
↓
Discover pattern/issue
↓
Implement solution
↓
← Update relevant doc ←
↓
Continue working
```

### What to Include

**Good Documentation Update:**

- **Specific:** Clear about what, when, and why
- **Example-driven:** Shows actual code
- **Contextual:** Explains when to use
- **Concise:** Gets to the point quickly

**Bad Documentation Update:**

- Vague: "Sometimes you might want to do X"
- No examples: Just prose explanation
- No context: "Do X" without explaining when
- Verbose: Walls of text without code

### Example Update

**Before (Missing Pattern):**

```markdown
## Variable Assignment

Use `assign` to create variables in Liquid.
```

**After (Pattern Added):**

````markdown
## Variable Assignment

### Inline Variables (Preferred)

For straightforward values, inline the liquid instead of declaring variables:

✅ **Do this:**

```liquid
<div class="component--{{ settings.style_modifier }}">
```
````

❌ **Don't do this:**

```liquid
{% assign component_class = 'component--' | append: settings.style_modifier %}
<div class="{{ component_class }}">
```

**Exception:** Use variables when the same complex calculation is used multiple times.

````

## Documentation Structure Guidelines

### File Organization

**Standards:**
- One file per major topic (liquid.md, javascript.md, etc.)
- Accessibility rules grouped in `accessibility/` subdirectory
- Related standards cross-reference each other

**Workflows:**
- One file per complete task
- Step-by-step format with clear sections
- Include prerequisites and validation steps

### Section Order

Standard documentation should follow this structure:

```markdown
# [Standard Name]

**Applies to:** [File patterns]
**Auto-apply:** [Yes/No with explanation]

## Overview
[Brief description of what this covers]

## Core Principles
[Fundamental rules that always apply]

## Patterns
[Common use cases with examples]

## Edge Cases
[Special scenarios and their solutions]

## Best Practices
[Recommendations and anti-patterns]

## Examples
[Real code from the project]
````

### Writing Style

**Be Direct:**

```markdown
✅ Use `const` over `let` unless necessary
❌ It is generally considered a best practice to prefer the usage of `const`
```

**Show, Don't Just Tell:**

````markdown
✅
**Good:**

```javascript
const isValid = product.available && product.price > 0;
```
````

**Bad:**

```javascript
let isValid;
if (product.available && product.price > 0) {
  isValid = true;
} else {
  isValid = false;
}
```

❌ Prefer simpler boolean assignments.

````

**Use Examples:**
Every principle should have a code example showing right and wrong approaches.

## Version Control

### Commit Documentation Updates

Documentation updates should be committed alongside the code changes that inspired them:

```bash
git add feature-file.liquid .shopify-claude-docs/standards/liquid.md
git commit -m "Add product filter with new inline variable pattern

Updated liquid.md to document inline variable preference based
on this implementation."
````

**Benefits:**

- Links documentation to actual code
- Shows documentation evolution in git history
- Makes reviews include documentation changes

### Documentation-Only Commits

Sometimes documentation updates aren't tied to code changes:

```bash
git commit -m "Clarify accordion accessibility focus management

Added details about focus trap implementation after
discovering confusion in previous implementations."
```

## Quality Checklist

Before considering a documentation update complete:

- [ ] **Specific:** Clearly states what, when, why
- [ ] **Example:** Includes working code example
- [ ] **Context:** Explains when to apply this guidance
- [ ] **Tested:** Example is from working code, not theoretical
- [ ] **Linked:** Cross-references to related docs where helpful
- [ ] **Concise:** Uses minimal words to convey maximum meaning
- [ ] **Formatted:** Follows markdown standards (code blocks, headers, etc.)
- [ ] **Committed:** Changes committed to git

## Anti-Patterns to Avoid

### Don't Write Aspirational Docs

❌ "We should use this pattern" (but don't actually)
✅ "Use this pattern" (because we actually do)

### Don't Defer Updates

❌ "I'll update docs later" (never happens)
✅ Update immediately while context is fresh

### Don't Document Without Examples

❌ Prose-only explanations
✅ Show working code examples

### Don't Create Orphan Docs

❌ Documentation not referenced anywhere
✅ Cross-link related documentation

### Don't Over-Document

❌ Every possible edge case and scenario
✅ Common patterns and actual issues encountered

## Maintenance Rhythm

### Continuous (Preferred)

- Update docs as you work
- No separate documentation phase
- Changes committed with code

### Periodic Reviews

While continuous updates are preferred, occasional reviews can catch:

- Outdated examples after refactoring
- Dead links after file moves
- Deprecated patterns still documented
- Missing cross-references

**Frequency:** As needed, not scheduled

## Success Indicators

Good living documentation shows these signs:

1. **Regular Updates:** Git history shows consistent documentation commits
2. **Practical Examples:** All examples come from actual project code
3. **Clear Evolution:** Can see documentation improve over time
4. **Reduced Questions:** Same questions don't arise repeatedly
5. **Developer Confidence:** Team feels empowered to make updates
6. **Code Quality:** Standards are actually followed in codebase

## Getting Started

New to living documents? Start here:

1. **Read this file** to understand the philosophy
2. **Pick one trigger** from the list above to watch for
3. **Make your first update** when you encounter it
4. **Commit the change** with your code
5. **Repeat** - it becomes natural quickly

Remember: Perfect documentation happens through many small improvements, not one comprehensive effort.

## Questions?

If you're unsure whether something warrants a documentation update:

**Ask yourself:**

- Would this help someone else in 6 months?
- Did this take me time to figure out?
- Is this non-obvious or surprising?
- Could this prevent a mistake?

**If yes to any:** Update the docs.

**If unsure:** Update anyway - removing is easier than remembering to add later.

---

**Living documents work because everyone contributes small improvements continuously.**
