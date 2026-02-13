# Input Group

A component for combining input fields with additional elements.

```tsx
import { EuroIcon } from 'lucide-react'
import { Input, InputGroup } from '@/components/ui'

export const App = () => {
  return (
    <InputGroup startElement={<EuroIcon />}>
      <Input placeholder="0.00" />
    </InputGroup>
  )
}

```

## Installation

Use the Park UI CLI to add the Input-group component to your project:

```bash
npx @park-ui/cli add input-group
```

## Usage

```tsx
import { Input, InputGroup } from '@/components/ui'
```

```tsx
<InputGroup startElement={} endElement={}>
  <Input />
</InputGroup>
```

## Examples

### Sizes

Use the `size` prop to change the size of the input group.

```tsx
import { EuroIcon, InfoIcon } from 'lucide-react'
import { Stack } from 'styled-system/jsx'
import { Input, InputGroup } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <InputGroup key={size} size={size} startElement={<EuroIcon />} endElement={<InfoIcon />}>
          <Input placeholder="0.00" size={size} />
        </InputGroup>
      ))}
    </Stack>
  )
}

```

### Variants

The input group automatically adapts to the variant of the input inside it.

```tsx
import { EuroIcon, InfoIcon } from 'lucide-react'
import { Stack } from 'styled-system/jsx'
import { Input, InputGroup } from '@/components/ui'

export const App = () => {
  const variants = ['outline', 'subtle', 'surface', 'flushed'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <InputGroup key={variant} startElement={<EuroIcon />} endElement={<InfoIcon />}>
          <Input placeholder="0.00" variant={variant} />
        </InputGroup>
      ))}
    </Stack>
  )
}

```

### With Button

Use the `endElement` prop to add a button to the end of the input.

```tsx
import { SearchIcon } from 'lucide-react'
import { IconButton, Input, InputGroup } from '@/components/ui'

export const App = () => {
  return (
    <InputGroup
      endElement={
        <IconButton variant="surface" size="xs" colorPalette="gray">
          <SearchIcon />
        </IconButton>
      }
    >
      <Input placeholder="Search" />
    </InputGroup>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |