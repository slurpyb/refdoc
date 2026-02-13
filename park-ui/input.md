# Input

A form input component for collecting text input from users.

```tsx
import { Input } from '@/components/ui'

export const App = () => {
  return <Input placeholder="Enter your email" />
}

```

## Installation

Use the Park UI CLI to add the Input component to your project:

```bash
npx @park-ui/cli add input
```

## Usage

```tsx
import { Input } from '@/components/ui'
```

```tsx
<Input placeholder="Enter your email" />
```

## Examples

### Variants

Use the `variant` prop to change the visual style of the input.

```tsx
import { Stack } from 'styled-system/jsx'
import { Input } from '@/components/ui'

export const App = () => {
  const variants = ['outline', 'subtle', 'surface', 'flushed'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Input key={variant} placeholder={variant} variant={variant} />
      ))}
    </Stack>
  )
}

```

### Sizes

Use the `size` prop to change the size of the input.

```tsx
import { Stack } from 'styled-system/jsx'
import { Input } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Input key={size} placeholder={size} size={size} />
      ))}
    </Stack>
  )
}

```

### Field

Compose the input with the `Field` component to add a label, helper text, and error message.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root>
      <Field.Label>Email</Field.Label>
      <Input placeholder="Enter your email" />
      <Field.HelperText>Your email will not be shared with anyone else.</Field.HelperText>
    </Field.Root>
  )
}

```

### Required

Pass the `required` prop to `Field.Root` and use the `Field.RequiredIndicator` to indicate that the input is required.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root required>
      <Field.Label>
        Email <Field.RequiredIndicator />
      </Field.Label>
      <Input placeholder="Enter your email" />
    </Field.Root>
  )
}

```

### Invalid

Pass the `invalid` prop to the `Field.Root` and use the `Field.ErrorText` to indicate that the input is invalid.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root invalid>
      <Field.Label>Email</Field.Label>
      <Input placeholder="Enter your email" />
      <Field.ErrorText>Please enter a valid email address.</Field.ErrorText>
    </Field.Root>
  )
}

```

### Element

Use the `startElement` and `endElement` on the `InputGroup` component to add an element to the start and end of the input.

```tsx
import { EuroIcon, InfoIcon, UserIcon } from 'lucide-react'
import { Stack } from 'styled-system/jsx'
import { Input, InputGroup } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4">
      <InputGroup startElement={<UserIcon />}>
        <Input placeholder="Username" />
      </InputGroup>

      <InputGroup endElement={<EuroIcon />}>
        <Input placeholder="0.00" />
      </InputGroup>

      <InputGroup startElement={<EuroIcon />} endElement={<InfoIcon />}>
        <Input placeholder="0.00" />
      </InputGroup>
    </Stack>
  )
}

```

### Addon

Use the `InputAddon` and `Group` components to add an addon to the input.

```tsx
import { AtSignIcon, EuroIcon } from 'lucide-react'
import { Stack } from 'styled-system/jsx'
import { Group, Input, InputAddon } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4">
      <Group attached>
        <InputAddon>https://</InputAddon>
        <Input placeholder="yoursite.com" />
      </Group>
      <Group attached>
        <InputAddon>
          <AtSignIcon />
        </InputAddon>
        <Input placeholder="Username" />
      </Group>
      <Group attached>
        <InputAddon>
          <EuroIcon />
        </InputAddon>
        <Input placeholder="0.00" />
        <InputAddon>EUR</InputAddon>
      </Group>
    </Stack>
  )
}

```

### Button

Use the `Group` component to attach a button to the input.

```tsx
import { Button, Group, Input } from '@/components/ui'

export const App = () => {
  return (
    <Group attached width="full">
      <Input placeholder="Enter your email" />
      <Button variant="outline" colorPalette="gray">
        Submit
      </Button>
    </Group>
  )
}

```

### Ref

Here's how to access the underlying element reference

```tsx
'use client'
import { useRef } from 'react'
import { Input } from '@/components/ui'

export const App = () => {
  const ref = useRef<HTMLInputElement>(null)
  return <Input ref={ref} />
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'outline' | `'outline' | 'surface' | 'subtle' | 'flushed'` |
| `size` | 'md' | `'2xs' | 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |