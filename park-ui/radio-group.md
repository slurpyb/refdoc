# Radio Group

A form input component for selecting one option from a set of choices.

```tsx
import { RadioGroup } from '@/components/ui'

export const App = () => {
  return (
    <RadioGroup.Root defaultValue="react">
      {items.map((item) => (
        <RadioGroup.Item key={item.value} value={item.value}>
          <RadioGroup.ItemHiddenInput />
          <RadioGroup.ItemControl />
          <RadioGroup.ItemText>{item.label}</RadioGroup.ItemText>
        </RadioGroup.Item>
      ))}
    </RadioGroup.Root>
  )
}

const items = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
]

```

## Installation

Use the Park UI CLI to add the Radio-group component to your project:

```bash
npx @park-ui/cli add radio-group
```

## Usage

```tsx
import { RadioGroup } from '@/components/ui'
```

```tsx
<RadioGroup.Root>
  <RadioGroup.Item>
    <RadioGroup.ItemHiddenInput />
    <RadioGroup.ItemControl />
    <RadioGroup.ItemText />
  </RadioGroup.Item>
</RadioGroup.Root>
```

:::info

If you prefer a closed component composition, check out the [snippet below](#closed-component).

:::

## Examples

### Controlled

Pass the `value` and `onValueChange` props to the `RadioGroup.Root` component to
control the selected radio button.

```tsx
'use client'
import { useState } from 'react'
import { RadioGroup } from '@/components/ui'

export const App = () => {
  const [value, setValue] = useState<string | null>('react')
  return (
    <RadioGroup.Root value={value} onValueChange={(e) => setValue(e.value)}>
      {items.map((item) => (
        <RadioGroup.Item key={item.value} value={item.value}>
          <RadioGroup.ItemHiddenInput />
          <RadioGroup.ItemControl />
          <RadioGroup.ItemText>{item.label}</RadioGroup.ItemText>
        </RadioGroup.Item>
      ))}
    </RadioGroup.Root>
  )
}

const items = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
]

```

### Colors

Pass the `colorPalette` prop to the `RadioGroup.Root` component to change the
color scheme of the component.

```tsx
import { Stack } from 'styled-system/jsx'
import { RadioGroup } from '@/components/ui'

export const App = () => {
  const colors = ['blue', 'green', 'amber', 'red'] as const
  return (
    <Stack gap="4">
      {colors.map((color) => (
        <RadioGroup.Root
          key={color}
          defaultValue="react"
          colorPalette={color}
          flexDir="row"
          gap="6"
        >
          {items.map((item) => (
            <RadioGroup.Item key={item.value} value={item.value}>
              <RadioGroup.ItemHiddenInput />
              <RadioGroup.ItemControl />
              <RadioGroup.ItemText>{item.label}</RadioGroup.ItemText>
            </RadioGroup.Item>
          ))}
        </RadioGroup.Root>
      ))}
    </Stack>
  )
}

const items = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
]

```

### Sizes

Pass the `size` prop to the `RadioGroup.Root` component to change the size of
the radio component.

```tsx
import { Wrap } from 'styled-system/jsx'
import { RadioGroup } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg'] as const
  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <RadioGroup.Root size={size} key={size} defaultValue={size}>
          <RadioGroup.Item value={size}>
            <RadioGroup.ItemHiddenInput />
            <RadioGroup.ItemControl />
            <RadioGroup.ItemText>Radio ({size})</RadioGroup.ItemText>
          </RadioGroup.Item>
        </RadioGroup.Root>
      ))}
    </Wrap>
  )
}

```

### Disabled

Pass the `disabled` prop to the `RadioGroup.Item` component to make the radio
disabled.

```tsx
import { RadioGroup } from '@/components/ui'

export const App = () => {
  return (
    <RadioGroup.Root defaultValue="react">
      {items.map((item) => (
        <RadioGroup.Item key={item.value} value={item.value} disabled={item.disabled}>
          <RadioGroup.ItemHiddenInput />
          <RadioGroup.ItemControl />
          <RadioGroup.ItemText>{item.label}</RadioGroup.ItemText>
        </RadioGroup.Item>
      ))}
    </RadioGroup.Root>
  )
}

const items = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
  { label: 'Svelte', value: 'svelte', disabled: true },
]

```

### Closed Component

Here's how to setup the Radio for a closed component composition.

```tsx
import { forwardRef, type InputHTMLAttributes } from 'react'
import * as StyledRadioGroup from '@/components/ui/radio-group'

export interface RadioProps extends StyledRadioGroup.ItemProps {
  inputProps?: InputHTMLAttributes<HTMLInputElement>
}

export const Radio = forwardRef<HTMLInputElement, RadioProps>(function Radio(props, ref) {
  const { children, inputProps, ...rest } = props
  return (
    <StyledRadioGroup.Item {...rest}>
      <StyledRadioGroup.ItemHiddenInput ref={ref} {...inputProps} />
      <StyledRadioGroup.ItemControl />
      {children && <StyledRadioGroup.ItemText>{children}</StyledRadioGroup.ItemText>}
    </StyledRadioGroup.Item>
  )
})

export const RadioGroup = StyledRadioGroup.Root

```

Here's how to use it:

```tsx
<RadioGroup>
  <Radio />
</RadioGroup>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'solid' | `'solid'` |
| `size` | 'md' | `'sm' | 'md' | 'lg'` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultValue` | - | `string`<br/>The initial value of the checked radio when rendered.
Use when you don't need to control the value of the radio group. |
| `disabled` | - | `boolean`<br/>If `true`, the radio group will be disabled |
| `form` | - | `string`<br/>The associate form of the underlying input. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  label: string
  indicator: string
  item: (value: string) => string
  itemLabel: (value: string) => string
  itemControl: (value: string) => string
  itemHiddenInput: (value: string) => string
}>`<br/>The ids of the elements in the radio. Useful for composition. |
| `name` | - | `string`<br/>The name of the input fields in the radio
(Useful for form submission). |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function called once a radio is checked |
| `orientation` | - | `'horizontal' | 'vertical'`<br/>Orientation of the radio group |
| `readOnly` | - | `boolean`<br/>Whether the checkbox is read-only |
| `value` | - | `string`<br/>The controlled value of the radio group |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean` |
| `invalid` | - | `boolean` |