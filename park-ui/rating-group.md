# Rating Group

A form input component for capturing user ratings and reviews.

```tsx
import { RatingGroup } from '@/components/ui'

export const App = () => {
  return (
    <RatingGroup.Root count={5} defaultValue={3}>
      <RatingGroup.HiddenInput />
      <RatingGroup.Control />
    </RatingGroup.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Rating-group component to your project:

```bash
npx @park-ui/cli add rating-group
```

## Usage

```tsx
import { RatingGroup } from '@/components/ui'
```

```tsx
<RatingGroup.Root>
  <RatingGroup.Label />
  <RatingGroup.HiddenInput />
  <RatingGroup.Control>
    <RatingGroup.Item>
      <RatingGroup.ItemIndicator />
    </RatingGroup.Item>
  </RatingGroup.Control>
</RatingGroup.Root>
```


## Shortcuts

The `RatingGroup` component also provides a set of shortcuts for common use cases.

### RatingControl

This component renders the number of rating items specified in the `count` prop.

This works:

```tsx
<RatingGroup.Control>
  {Array.from({ length: 5 }).map((_, index) => (
    <RatingGroup.Item key={index} index={index + 1}>
      <RatingGroup.ItemIndicator />
    </RatingGroup.Item>
  ))}
</RatingGroup.Control>
```

This might be more concise, if you don't need to customize the rating icons:

```tsx
<RatingGroup.Control />
```

## Examples

### Sizes

Use the `size` prop to change the size of the rating component.

```tsx
import { Stack } from 'styled-system/jsx'
import { RatingGroup } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const

  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <RatingGroup.Root key={size} count={5} defaultValue={3} size={size}>
          <RatingGroup.HiddenInput />
          <RatingGroup.Control />
        </RatingGroup.Root>
      ))}
    </Stack>
  )
}

```

### Controlled

Use the `value` and `onValueChange` prop to control the rating value.

```tsx
'use client'
import { useState } from 'react'
import { RatingGroup } from '@/components/ui'

export const App = () => {
  const [value, setValue] = useState(3)
  return (
    <RatingGroup.Root count={5} value={value} onValueChange={(e) => setValue(e.value)}>
      <RatingGroup.HiddenInput />
      <RatingGroup.Control />
    </RatingGroup.Root>
  )
}

```

### ReadOnly

Use the `readOnly` prop to make the rating component read-only.

```tsx
import { RatingGroup } from '@/components/ui'

export const App = () => {
  return (
    <RatingGroup.Root readOnly count={5} defaultValue={3}>
      <RatingGroup.HiddenInput />
      <RatingGroup.Control />
    </RatingGroup.Root>
  )
}

```

### Custom Icon

Use the `icon` prop to pass a custom icon to the rating component. This will override the default star icon.

```tsx
import { HeartIcon } from 'lucide-react'
import { RatingGroup } from '@/components/ui'

export const App = () => {
  return (
    <RatingGroup.Root count={5} defaultValue={3}>
      <RatingGroup.HiddenInput />
      <RatingGroup.Control>
        <RatingGroup.Items icon={<HeartIcon />} />
      </RatingGroup.Control>
    </RatingGroup.Root>
  )
}

```

### Label

Render the `RatingGroup.Label` component to provide a human-readable label for the rating component.

```tsx
import { RatingGroup } from '@/components/ui'

export const App = () => {
  return (
    <RatingGroup.Root count={5} defaultValue={3}>
      <RatingGroup.HiddenInput />
      <RatingGroup.Label>Rating</RatingGroup.Label>
      <RatingGroup.Control />
    </RatingGroup.Root>
  )
}

```

### Half Star

Use the `allowHalf` prop to allow half-star ratings.

```tsx
import { RatingGroup } from '@/components/ui'

export const App = () => {
  return (
    <RatingGroup.Root allowHalf count={5} defaultValue={3.5}>
      <RatingGroup.HiddenInput />
      <RatingGroup.Control />
    </RatingGroup.Root>
  )
}

```

### Colors

Use the `colorPalette` prop to change the color of the rating.

```tsx
import { Stack } from 'styled-system/jsx'
import { RatingGroup } from '@/components/ui'

export const App = () => {
  const colors = ['blue', 'green', 'amber', 'red'] as const
  return (
    <Stack gap="4">
      {colors.map((color) => (
        <RatingGroup.Root key={color} count={5} defaultValue={3} colorPalette={color}>
          <RatingGroup.HiddenInput />
          <RatingGroup.Control />
        </RatingGroup.Root>
      ))}
    </Stack>
  )
}

```

### Closed Component

Here's how to setup the Rating for a closed component composition.

```tsx
import { forwardRef, type ReactElement, type ReactNode } from 'react'
import { RatingGroup as StyledRatingGroup } from '@/components/ui'

export interface RatingProps extends StyledRatingGroup.RootProps {
  icon?: ReactElement
  count?: number
  label?: ReactNode
}

export const RatingGroup = forwardRef<HTMLDivElement, RatingProps>(function Rating(props, ref) {
  const { icon, count = 5, label, ...rest } = props
  return (
    <StyledRatingGroup.Root ref={ref} count={count} {...rest}>
      {label && <StyledRatingGroup.Label>{label}</StyledRatingGroup.Label>}
      <StyledRatingGroup.HiddenInput />
      <StyledRatingGroup.Control>
        <StyledRatingGroup.Items icon={icon} />
      </StyledRatingGroup.Control>
    </StyledRatingGroup.Root>
  )
})

```

So that you can use it like this:

```tsx
<RatingGroup defaultValue={3} size="sm" />
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |
| `count` | 5 | `number`<br/>The total number of ratings. |
| `allowHalf` | - | `boolean`<br/>Whether to allow half stars. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `autoFocus` | - | `boolean`<br/>Whether to autofocus the rating. |
| `defaultValue` | - | `number`<br/>The initial value of the rating when rendered.
Use when you don't need to control the value of the rating. |
| `disabled` | - | `boolean`<br/>Whether the rating is disabled. |
| `form` | - | `string`<br/>The associate form of the underlying input element. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  label: string
  hiddenInput: string
  control: string
  item: (id: string) => string
}>`<br/>The ids of the elements in the rating. Useful for composition. |
| `name` | - | `string`<br/>The name attribute of the rating element (used in forms). |
| `onHoverChange` | - | `(details: HoverChangeDetails) => void`<br/>Function to be called when the rating value is hovered. |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function to be called when the rating value changes. |
| `readOnly` | - | `boolean`<br/>Whether the rating is readonly. |
| `required` | - | `boolean`<br/>Whether the rating is required. |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `value` | - | `number`<br/>The controlled value of the rating |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `number` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |