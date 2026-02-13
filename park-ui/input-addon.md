# Input Addon

A component for adding prefix or suffix content to input fields.

```tsx
import { EuroIcon } from 'lucide-react'
import { Group, Input, InputAddon } from '@/components/ui'

export const App = () => {
  return (
    <Group attached width="full">
      <InputAddon>
        <EuroIcon />
      </InputAddon>
      <Input placeholder="0.00" />
      <InputAddon>EUR</InputAddon>
    </Group>
  )
}

```

## Installation

Use the Park UI CLI to add the Input-addon component to your project:

```bash
npx @park-ui/cli add input-addon
```

## Usage

```tsx
import { Group, Input, InputAddon } from '@/components/ui'
```

```tsx
<Group>
  <InputAddon />
  <Input />
  <InputAddon />
</Group>
```

## Examples

### Sizes

Use the `size` prop to change the size of the input addon.

```tsx
import { EuroIcon } from 'lucide-react'
import { Stack } from 'styled-system/jsx'
import { Group, Input, InputAddon } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Group key={size} attached>
          <InputAddon size={size}>
            <EuroIcon />
          </InputAddon>
          <Input placeholder="0.00" size={size} />
          <InputAddon>EUR</InputAddon>
        </Group>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the visual style of the input addon.

```tsx
import { EuroIcon } from 'lucide-react'
import { Stack } from 'styled-system/jsx'
import { Group, Input, InputAddon } from '@/components/ui'

export const App = () => {
  const variants = ['outline', 'subtle', 'surface'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Group key={variant} attached>
          <InputAddon variant={variant}>
            <EuroIcon />
          </InputAddon>
          <Input placeholder="0.00" variant={variant} />
          <InputAddon variant={variant}>EUR</InputAddon>
        </Group>
      ))}
    </Stack>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'outline' | `'outline' | 'surface' | 'subtle'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |