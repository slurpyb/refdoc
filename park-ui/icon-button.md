# Icon Button

A button component designed specifically for displaying icons.

```tsx
import { SendIcon } from 'lucide-react'
import { IconButton } from '@/components/ui'

export const App = () => {
  return (
    <IconButton aria-label="Send message">
      <SendIcon />
    </IconButton>
  )
}

```

## Installation

Use the Park UI CLI to add the Icon-button component to your project:

```bash
npx @park-ui/cli add icon-button
```

## Usage

```tsx
import { IconButton } from '@/components/ui'
```

```tsx
<IconButton aria-label="Search">
  <SearchIcon />
</IconButton>
```

## Examples

### Sizes

Use the `size` prop to change the size of the button.

```tsx
import { PhoneIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { IconButton } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <IconButton size="xs" aria-label="Call us">
        <PhoneIcon />
      </IconButton>
      <IconButton size="sm" aria-label="Call us">
        <PhoneIcon />
      </IconButton>
      <IconButton size="md" aria-label="Call us">
        <PhoneIcon />
      </IconButton>
      <IconButton size="lg" aria-label="Call us">
        <PhoneIcon />
      </IconButton>
      <IconButton size="xl" aria-label="Call us">
        <PhoneIcon />
      </IconButton>
      <IconButton size="2xl" aria-label="Call us">
        <PhoneIcon />
      </IconButton>
    </Wrap>
  )
}

```

### Variants

Use the `variant` prop to change the appearance of the button.

```tsx
import { SearchIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { IconButton } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <IconButton variant="solid" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton variant="surface" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton variant="subtle" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton variant="outline" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton variant="plain" aria-label="Search">
        <SearchIcon />
      </IconButton>
    </Wrap>
  )
}

```

### Colors

Use the `colorPalette` prop to change the appearance of the button.

```tsx
import { SearchIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { IconButton } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <IconButton colorPalette="red" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton colorPalette="green" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton colorPalette="blue" aria-label="Search">
        <SearchIcon />
      </IconButton>
      <IconButton colorPalette="amber" aria-label="Search">
        <SearchIcon />
      </IconButton>
    </Wrap>
  )
}

```

### Rounded

Set the `borderRadius` prop to `full` to get a rounded button.

```tsx
import { SendIcon } from 'lucide-react'
import { IconButton } from '@/components/ui'

export const App = () => {
  return (
    <IconButton borderRadius="full" aria-label="Send message">
      <SendIcon />
    </IconButton>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'solid' | `'solid' | 'surface' | 'subtle' | 'outline' | 'plain'` |
| `size` | 'md' | `'2xs' | 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |