# Progress

A display component for showing task completion and loading states.

```tsx
import { Progress } from '@/components/ui'

export const App = () => {
  return (
    <Progress.Root defaultValue={42}>
      <Progress.Track>
        <Progress.Range />
      </Progress.Track>
    </Progress.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Progress component to your project:

```bash
npx @park-ui/cli add progress
```

## Usage

```tsx
import { Progress } from '@/components/ui'
```

```tsx
<Progress.Root>
  <Progress.Track>
    <Progress.Range />
  </Progress.Track>
  <Progress.Label />
  <Progress.ValueText />
</Progress.Root>
```

## Examples

### Sizes

Use the `size` prop to change the size of the progress bar.

```tsx
import { Stack } from 'styled-system/jsx'
import { Progress } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Progress.Root key={size} size={size}>
          <Progress.Track>
            <Progress.Range />
          </Progress.Track>
        </Progress.Root>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the visual style of the progress bar.

```tsx
import { Stack } from 'styled-system/jsx'
import { Progress } from '@/components/ui'

export const App = () => {
  const variants = ['solid', 'subtle'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Progress.Root key={variant} defaultValue={42} variant={variant}>
          <Progress.Track>
            <Progress.Range />
          </Progress.Track>
        </Progress.Root>
      ))}
    </Stack>
  )
}

```

### Colors

Use the `colorPalette` prop to change the color of the progress bar.

```tsx
import { Stack } from 'styled-system/jsx'
import { Progress } from '@/components/ui'

export const App = () => {
  const colors = ['blue', 'green', 'amber', 'red'] as const
  return (
    <Stack gap="4">
      {colors.map((color) => (
        <Progress.Root key={color} defaultValue={42} colorPalette={color}>
          <Progress.Track>
            <Progress.Range />
          </Progress.Track>
        </Progress.Root>
      ))}
    </Stack>
  )
}

```

### Inline Label

Compose the `Progress.Label` and `Progress.ValueText` components to create an inline label for the progress bar.

```tsx
import { HStack } from 'styled-system/jsx'
import { Progress } from '@/components/ui'

export const App = () => {
  return (
    <Progress.Root defaultValue={42}>
      <HStack gap="4">
        <Progress.Label>Usage</Progress.Label>
        <Progress.Track flex="1">
          <Progress.Range />
        </Progress.Track>
        <Progress.ValueText />
      </HStack>
    </Progress.Root>
  )
}

```

### Indeterminate

Set the value to `null` to show an indeterminate progress bar.

```tsx
import { Progress } from '@/components/ui'

export const App = () => {
  return (
    <Progress.Root value={null}>
      <Progress.Track>
        <Progress.Range />
      </Progress.Track>
    </Progress.Root>
  )
}

```

### Stripes

Set the `striped` prop to `true` to add stripes to the progress bar.

```tsx
import { Progress } from '@/components/ui'

export const App = () => {
  return (
    <Progress.Root defaultValue={42} striped>
      <Progress.Track>
        <Progress.Range />
      </Progress.Track>
    </Progress.Root>
  )
}

```

### Animated Stripes

Set the `animated` prop to `true` to animate the stripes.

```tsx
import { Progress } from '@/components/ui'

export const App = () => {
  return (
    <Progress.Root defaultValue={42} striped animated>
      <Progress.Track>
        <Progress.Range />
      </Progress.Track>
    </Progress.Root>
  )
}

```

### Closed Component

Here's how to setup the progress for a closed component composition.

```tsx
import { forwardRef, type ReactNode } from 'react'
import { Progress as StyledProgress } from '@/components/ui'

interface ProgressProps extends StyledProgress.RootProps {
  showValueText?: boolean
  valueText?: ReactNode
  label?: ReactNode
}

export const Progress = forwardRef<HTMLDivElement, ProgressProps>(function Progress(props, ref) {
  const { showValueText, valueText, label, ...rest } = props
  return (
    <StyledProgress.Root {...rest} ref={ref}>
      {label && <StyledProgress.Label>{label}</StyledProgress.Label>}
      <StyledProgress.Track>
        <StyledProgress.Range />
      </StyledProgress.Track>
      {showValueText && <StyledProgress.ValueText>{valueText}</StyledProgress.ValueText>}
    </StyledProgress.Root>
  )
})

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'solid' | `'solid' | 'subtle'` |
| `shape` | 'rounded' | `'square' | 'rounded' | 'full'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |
| `defaultValue` | 50 | `number`<br/>The initial value of the progress bar when rendered.
Use when you don't need to control the value of the progress bar. |
| `formatOptions` | { style: \percent\ } | `NumberFormatOptions`<br/>The options to use for formatting the value. |
| `locale` | \en-US\ | `string`<br/>The locale to use for formatting the value. |
| `max` | 100 | `number`<br/>The maximum allowed value of the progress bar. |
| `min` | 0 | `number`<br/>The minimum allowed value of the progress bar. |
| `orientation` | \horizontal\ | `'horizontal' | 'vertical'`<br/>The orientation of the element. |
| `striped` | - | `boolean` |
| `animated` | - | `boolean` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{ root: string; track: string; label: string; circle: string }>`<br/>The ids of the elements in the progress bar. Useful for composition. |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Callback fired when the value changes. |
| `translations` | - | `IntlTranslations`<br/>The localized messages to use. |
| `value` | - | `number`<br/>The controlled value of the progress bar. |

### View

| Prop | Default | Type |
| --- | --- | --- |
| `state`* | - | `ProgressState` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |