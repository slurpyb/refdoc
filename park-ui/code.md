# Code

A typography component for displaying inline code snippets.

```tsx
import { Code } from '@/components/ui'

export const App = () => {
  return <Code>{`console.log("Hello, world!")`}</Code>
}

```

## Installation

Use the Park UI CLI to add the Code component to your project:

```bash
npx @park-ui/cli add code
```

## Usage

```tsx
import { Code } from '@/components/ui'
```

```tsx
<Code>Hello world</Code>
```

## Examples

### Sizes

Use the `size` prop to change the size of the code component.

```tsx
import { Stack } from 'styled-system/jsx'
import { Code } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4" alignItems="start">
      {sizes.map((size) => (
        <Code key={size} size={size}>
          console.log()
        </Code>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the appearance of the code component.

```tsx
import { Stack } from 'styled-system/jsx'
import { Code } from '@/components/ui'

export const App = () => {
  const variants = ['solid', 'surface', 'outline', 'subtle', 'plain'] as const
  return (
    <Stack gap="4" alignItems="start">
      {variants.map((variant) => (
        <Code key={variant} variant={variant}>
          console.log()
        </Code>
      ))}
    </Stack>
  )
}

```

### Colors

Use the `colorPalette` prop to change the color scheme of the component.

```tsx
import { Stack, Wrap } from 'styled-system/jsx'
import { Code } from '@/components/ui'

export const App = () => {
  const colors = ['blue', 'green', 'amber', 'red'] as const
  return (
    <Stack gap="4" align="flex-start">
      {colors.map((colorPalette) => (
        <Wrap key={colorPalette} gap="4">
          <Code colorPalette={colorPalette} variant="solid">
            console.log()
          </Code>
          <Code colorPalette={colorPalette} variant="outline">
            console.log()
          </Code>
          <Code colorPalette={colorPalette} variant="subtle">
            console.log()
          </Code>
          <Code colorPalette={colorPalette} variant="surface">
            console.log()
          </Code>
        </Wrap>
      ))}
    </Stack>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'subtle' | `'solid' | 'surface' | 'subtle' | 'outline' | 'plain'` |
| `size` | 'md' | `'sm' | 'md' | 'lg' | 'xl'` |