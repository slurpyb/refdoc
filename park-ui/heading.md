# Heading

A typography component for displaying page and section headings.

```tsx
import { Heading } from '@/components/ui'

export const App = () => {
  return <Heading>Sphinx of black quartz, judge my vow.</Heading>
}

```

## Installation

Use the Park UI CLI to add the Heading component to your project:

```bash
npx @park-ui/cli add heading
```

## Usage

```tsx
import { Heading } from '@/components/ui'
```

```tsx
<Heading>I'm a heading</Heading>
```

## Examples

### Sizes

Use the `textStyle` prop to change the size of the heading.

```tsx
import { Stack } from 'styled-system/jsx'
import { Heading } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="0">
      <Heading textStyle="xs">Ag</Heading>
      <Heading textStyle="sm">Ag</Heading>
      <Heading textStyle="md">Ag</Heading>
      <Heading textStyle="lg">Ag</Heading>
      <Heading textStyle="xl">Ag</Heading>
      <Heading textStyle="2xl">Ag</Heading>
      <Heading textStyle="3xl">Ag</Heading>
      <Heading textStyle="4xl">Ag</Heading>
      <Heading textStyle="5xl">Ag</Heading>
      <Heading textStyle="6xl">Ag</Heading>
      <Heading textStyle="7xl">Ag</Heading>
    </Stack>
  )
}

```

{/* ### Highlight

Compose the `Heading` component with the `Highlight` component to highlight text.

<ComponentExample name="highlight" /> */}

### As another element

Use the `as` prop to render the heading as another HTML element.

```tsx
import { Stack } from 'styled-system/jsx'
import { Heading } from '@/components/ui'

export const App = () => {
  return (
    <Stack>
      <Heading as="h1">Level 1</Heading>
      <Heading as="h2">Level 2</Heading>
      <Heading as="h3">Level 3</Heading>
    </Stack>
  )
}

```

### Weights

Use the `fontWeight` prop to change the weight of the heading component.

```tsx
import { Stack } from 'styled-system/jsx'
import { Heading } from '@/components/ui'

export const App = () => {
  return (
    <Stack>
      <Heading fontWeight="light">Sphinx of black quartz, judge my vow.</Heading>
      <Heading fontWeight="normal">Sphinx of black quartz, judge my vow.</Heading>
      <Heading fontWeight="medium">Sphinx of black quartz, judge my vow.</Heading>
      <Heading fontWeight="semibold">Sphinx of black quartz, judge my vow.</Heading>
      <Heading fontWeight="bold">Sphinx of black quartz, judge my vow.</Heading>
    </Stack>
  )
}

```

## Props

<PropsTable />