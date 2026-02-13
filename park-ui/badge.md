# Badge

A component for displaying small labels and status indicators.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Badge } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Badge>Default</Badge>
      <Badge colorPalette="green">Success</Badge>
      <Badge colorPalette="red">Removed</Badge>
      <Badge colorPalette="purple">New</Badge>
    </Wrap>
  )
}

```

## Installation

Use the Park UI CLI to add the Badge component to your project:

```bash
npx @park-ui/cli add badge
```

## Usage

```tsx
import { Badge } from '@/components/ui'
```

```tsx
<Badge>Badge</Badge>
```

## Examples

### Icon

Render an icon within the badge directly.

```tsx
import { StarIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { Badge } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Badge variant="solid" colorPalette="blue">
        <StarIcon /> New
      </Badge>
      <Badge variant="solid" colorPalette="green">
        New <StarIcon />
      </Badge>
    </Wrap>
  )
}

```

### Variants

Use the `variant` prop to change the appearance of the badge.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Badge } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Badge variant="solid">Solid</Badge>
      <Badge variant="surface">Surface</Badge>
      <Badge variant="subtle">Subtle</Badge>
      <Badge variant="outline">Outline</Badge>
    </Wrap>
  )
}

```

### Sizes

Use the `size` prop to change the size of the badge.

```tsx
import { StarIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { Badge } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg', 'xl'] as const
  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <Badge key={size} size={size}>
          <StarIcon />
          Badge
        </Badge>
      ))}
    </Wrap>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'subtle' | `'solid' | 'surface' | 'subtle' | 'outline'` |
| `size` | 'md' | `'sm' | 'md' | 'lg' | 'xl' | '2xl'` |