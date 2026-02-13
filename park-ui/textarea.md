# Textarea

A form input component for entering multi-line text.

```tsx
import { Textarea } from '@/components/ui'

export const App = () => {
  return <Textarea placeholder="Enter your comment" />
}

```

## Installation

Use the Park UI CLI to add the Textarea component to your project:

```bash
npx @park-ui/cli add textarea
```

## Usage

```tsx
import { Textarea } from '@/components/ui'
```

```tsx
<Textarea placeholder="Enter your message" />
```

## Examples

### Variants

Use the `variant` prop to change the visual style of the textarea.

```tsx
import { Stack } from 'styled-system/jsx'
import { Textarea } from '@/components/ui'

export const App = () => {
  const variants = ['outline', 'subtle', 'surface', 'flushed'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Textarea key={variant} placeholder={variant} variant={variant} />
      ))}
    </Stack>
  )
}

```

### Sizes

Use the `size` prop to change the size of the textarea.

```tsx
import { Stack } from 'styled-system/jsx'
import { Textarea } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const

  return (
    <Stack gap="4">
      {sizes.map((size, index) => (
        <Textarea key={size} placeholder={`size (${size})`} size={size} rows={index + 1} />
      ))}
    </Stack>
  )
}

```

### Resize

Use the `resize` prop to control the resize behavior of the textarea.

```tsx
import { Stack } from 'styled-system/jsx'
import { Textarea } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4" maxW="50%">
      <Textarea resize="none" placeholder="none" />
      <Textarea resize="vertical" placeholder="vertical" />
      <Textarea resize="horizontal" placeholder="horizontal" />
      <Textarea resize="both" placeholder="both" />
    </Stack>
  )
}

```

To limit the maximum height (or rows) of the textarea, we recommend using the `maxHeight` prop and setting the value to a `lh` unit.

```tsx
<Textarea maxH="5lh" />
```
### Autoresize

Use the `autoresize` prop to make the textarea autoresize vertically as you type.

```tsx
import { Textarea } from '@/components/ui'

export const App = () => {
  return <Textarea placeholder="autoresize" autoresize />
}

```

### Field

Compose the textarea with the `Field` component to add a label, helper text, and error message.

```tsx
import { Field, Textarea } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root>
      <Field.Label>Comment</Field.Label>
      <Textarea placeholder="Enter your comment" />
      <Field.HelperText>A short comment about your experience with our product.</Field.HelperText>
    </Field.Root>
  )
}

```

### Required

Pass the `required` prop to `Field.Root` and use the `Field.RequiredIndicator` to indicate that the textarea is required.

```tsx
import { Field, Textarea } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root required>
      <Field.Label>
        Comment <Field.RequiredIndicator />
      </Field.Label>
      <Textarea placeholder="Enter your comment" />
    </Field.Root>
  )
}

```

### Invalid

Pass the `invalid` prop to the `Field.Root` and use the `Field.ErrorText` to indicate that the textarea is invalid.

```tsx
import { Field, Textarea } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root invalid>
      <Field.Label>Comment</Field.Label>
      <Textarea placeholder="Enter your comment" />
      <Field.ErrorText>There was an error with your submission</Field.ErrorText>
    </Field.Root>
  )
}

```

### Ref

Here's how to access the underlying element reference

```tsx
'use client'
import { useRef } from 'react'
import { Textarea } from '@/components/ui'

export const App = () => {
  const ref = useRef<HTMLTextAreaElement>(null)
  return <Textarea ref={ref} />
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'surface' | `'outline' | 'surface' | 'subtle' | 'flushed'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |