# Kbd

A typography component for displaying keyboard input and shortcuts.

```tsx
import { Kbd } from '@/components/ui'

export const App = () => {
  return <Kbd>Shift + Tab</Kbd>
}

```

## Installation

Use the Park UI CLI to add the Kbd component to your project:

```bash
npx @park-ui/cli add kbd
```

## Usage

```tsx
import { Kbd } from '@/components/ui'
```

```tsx
<Kbd>F12</Kbd>
```

## Examples

### Combinations

Display keyboard shortcuts that require multiple keys pressed simultaneously:

```tsx
import { HStack } from 'styled-system/jsx'
import { Kbd } from '@/components/ui'

export const App = () => {
  return (
    <HStack gap="1">
      <Kbd>ctrl</Kbd>+<Kbd>shift</Kbd>+<Kbd>del</Kbd>
    </HStack>
  )
}

```

### Modifier Keys

Showcase common modifier keys using their symbolic representations:

```tsx
import { Wrap } from 'styled-system/jsx'
import { Kbd } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Kbd>⌘</Kbd>
      <Kbd>⌥</Kbd>
      <Kbd>⇧</Kbd>
      <Kbd>⌃</Kbd>
    </Wrap>
  )
}

```

### Variants

Customize the appearance with different visual styles to match your design:

```tsx
import { Wrap } from 'styled-system/jsx'
import { Kbd } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Kbd variant="solid">⌘</Kbd>
      <Kbd variant="surface">⌘</Kbd>
      <Kbd variant="subtle">⌘</Kbd>
      <Kbd variant="outline">⌘</Kbd>
      <Kbd variant="plain">⌘</Kbd>
    </Wrap>
  )
}

```

### Sizes

Adjust the size to match surrounding text or interface elements:

```tsx
import { Wrap } from 'styled-system/jsx'
import { Kbd } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Kbd size="sm">Shift + Tab</Kbd>
      <Kbd size="md">Shift + Tab</Kbd>
      <Kbd size="lg">Shift + Tab</Kbd>
      <Kbd size="xl">Shift + Tab</Kbd>
    </Wrap>
  )
}

```

### Inline

Integrate keyboard shortcuts naturally within instructional text:

```tsx
import { Kbd, Text } from '@/components/ui'

export const App = () => {
  return (
    <Text>
      Press <Kbd>F12</Kbd> to open DevTools
    </Text>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'subtle' | `'solid' | 'surface' | 'outline' | 'subtle' | 'plain'` |
| `size` | 'md' | `'sm' | 'md' | 'lg' | 'xl'` |