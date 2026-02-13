# Close Button

A button component specifically designed for closing modals and overlays.

```tsx
import { CloseButton } from '@/components/ui'

export const App = () => {
  return <CloseButton />
}

```

## Installation

Use the Park UI CLI to add the Close-button component to your project:

```bash
npx @park-ui/cli add close-button
```

## Usage

```tsx
import { CloseButton } from '@/components/ui'
```

```tsx
<CloseButton />
```

## Examples

### Sizes

Use the `size` prop to change the size of the close button.

```tsx
import { Wrap } from 'styled-system/jsx'
import { CloseButton } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <CloseButton size="xs" />
      <CloseButton size="sm" />
      <CloseButton size="md" />
      <CloseButton size="lg" />
      <CloseButton size="xl" />
    </Wrap>
  )
}

```

### Variants

Use the `variant` prop to change the appearance of the close button.

```tsx
import { Wrap } from 'styled-system/jsx'
import { CloseButton } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <CloseButton variant="solid" />
      <CloseButton variant="surface" />
      <CloseButton variant="subtle" />
      <CloseButton variant="outline" />
      <CloseButton variant="plain" />
    </Wrap>
  )
}

```

### Custom Icon

Pass the custom icon to the `children` of the close button component.

```tsx
import { XCircleIcon } from 'lucide-react'
import { CloseButton } from '@/components/ui'

export const App = () => {
  return (
    <CloseButton>
      <XCircleIcon />
    </CloseButton>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'solid' | `'solid' | 'surface' | 'subtle' | 'outline' | 'plain'` |
| `size` | 'md' | `'2xs' | 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |