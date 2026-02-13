# Spinner

A feedback component for indicating loading or processing states.

```tsx
import { Spinner } from '@/components/ui'

export const App = () => {
  return <Spinner />
}

```

## Installation

Use the Park UI CLI to add the Spinner component to your project:

```bash
npx @park-ui/cli add spinner
```

## Usage

```tsx
import { Spinner } from '@/components/ui'
```

```tsx
<Spinner />
```

## Examples

### Sizes

Use the `size` prop to change the size of the spinner.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Spinner } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Spinner size="xs" />
      <Spinner size="sm" />
      <Spinner size="md" />
      <Spinner size="lg" />
      <Spinner size="xl" />
      <Spinner size="2xl" />
    </Wrap>
  )
}

```

### Colors

Use the `colorPalette` prop to change the color scheme of the spinner.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Spinner } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Spinner color="colorPalette.9" colorPalette="red" />
      <Spinner color="colorPalette.9" colorPalette="green" />
      <Spinner color="colorPalette.9" colorPalette="blue" />
      <Spinner color="colorPalette.9" colorPalette="amber" />
    </Wrap>
  )
}

```

### Track Color

Use the `--spinner-track-color` variable to change the color of the spinner's track.

```tsx
import { Spinner } from '@/components/ui'

export const App = () => {
  return <Spinner css={{ '--spinner-track-color': 'colors.gray.subtle.bg' }} />
}

```

### Speed

Use the `animationDuration` prop to change the speed of the spinner.

```tsx
import { Spinner } from '@/components/ui'

export const App = () => {
  return <Spinner animationDuration=".8s" />
}

```

### Thickness

Use the `borderWidth` prop to change the thickness of the spinner.

```tsx
import { Spinner } from '@/components/ui'

export const App = () => {
  return <Spinner borderWidth="4px" />
}

```

### Label

Compose the spinner with a label to provide additional context.

```tsx
import { VStack } from 'styled-system/jsx'
import { Spinner, Text } from '@/components/ui'

export const App = () => {
  return (
    <VStack gap="1.5">
      <Spinner />
      <Text color="fg.muted">Loading Users ...</Text>
    </VStack>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'inherit' | 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |