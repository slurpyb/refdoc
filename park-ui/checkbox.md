# Checkbox

A form input component for toggling between checked and unchecked states.

```tsx
import { Checkbox } from '@/components/ui'

export const App = () => {
  return (
    <Checkbox.Root defaultChecked>
      <Checkbox.HiddenInput />
      <Checkbox.Control>
        <Checkbox.Indicator />
      </Checkbox.Control>
      <Checkbox.Label>Label</Checkbox.Label>
    </Checkbox.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Checkbox component to your project:

```bash
npx @park-ui/cli add checkbox
```

## Usage

```tsx
import { Checkbox } from '@/components/ui'
```

```tsx
<Checkbox.Root>
  <Checkbox.HiddenInput />
  <Checkbox.Control>
    <Checkbox.Indicator />
  </Checkbox.Control>
  <Checkbox.Label />
</Checkbox.Root>
```

:::info

If you prefer a closed component composition, check out the [snippet below](#closed-component).

:::


## Examples

### Variants

Customize the appearance with different visual styles to match your design:

```tsx
import { Stack } from 'styled-system/jsx'
import { Checkbox } from '@/components/ui'

export const App = () => {
  const variants = ['solid', 'surface', 'subtle', 'outline', 'plain'] as const
  return (
    <Stack gap="4" alignItems="start">
      {variants.map((variant) => (
        <Checkbox.Root variant={variant} key={variant} defaultChecked>
          <Checkbox.HiddenInput />
          <Checkbox.Control>
            <Checkbox.Indicator />
          </Checkbox.Control>
          <Checkbox.Label>Label</Checkbox.Label>
        </Checkbox.Root>
      ))}
    </Stack>
  )
}

```

### Colors

Use the `colorPalette` prop to change the color of the checkbox:

```tsx
import { Stack } from 'styled-system/jsx'
import { Checkbox } from '@/components/ui'

export const App = () => {
  const colors = ['blue', 'green', 'amber', 'red'] as const

  return (
    <Stack gap="4" alignItems="start">
      {colors.map((color) => (
        <Checkbox.Root colorPalette={color} key={color} defaultChecked>
          <Checkbox.HiddenInput />
          <Checkbox.Control>
            <Checkbox.Indicator />
          </Checkbox.Control>
          <Checkbox.Label>Label</Checkbox.Label>
        </Checkbox.Root>
      ))}
    </Stack>
  )
}

```

### Sizes

Adjust the size to match surrounding text or interface elements:

```tsx
import { Stack } from 'styled-system/jsx'
import { Checkbox } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg'] as const
  return (
    <Stack gap="4" alignItems="start">
      {sizes.map((size) => (
        <Checkbox.Root size={size} key={size} defaultChecked>
          <Checkbox.HiddenInput />
          <Checkbox.Control>
            <Checkbox.Indicator />
          </Checkbox.Control>
          <Checkbox.Label>Label</Checkbox.Label>
        </Checkbox.Root>
      ))}
    </Stack>
  )
}

```

### States

Pass the `disabled` or `invalid` prop to the `Checkbox.Root` component to change the visual state of the checkbox.

```tsx
import { Stack } from 'styled-system/jsx'
import { Checkbox } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4" alignItems="start">
      <Checkbox.Root disabled>
        <Checkbox.HiddenInput />
        <Checkbox.Control>
          <Checkbox.Indicator />
        </Checkbox.Control>
        <Checkbox.Label>Disabled</Checkbox.Label>
      </Checkbox.Root>

      <Checkbox.Root defaultChecked disabled>
        <Checkbox.HiddenInput />
        <Checkbox.Control>
          <Checkbox.Indicator />
        </Checkbox.Control>
        <Checkbox.Label>Disabled</Checkbox.Label>
      </Checkbox.Root>

      <Checkbox.Root readOnly>
        <Checkbox.HiddenInput />
        <Checkbox.Control>
          <Checkbox.Indicator />
        </Checkbox.Control>
        <Checkbox.Label>Readonly</Checkbox.Label>
      </Checkbox.Root>

      <Checkbox.Root invalid>
        <Checkbox.HiddenInput />
        <Checkbox.Control>
          <Checkbox.Indicator />
        </Checkbox.Control>
        <Checkbox.Label>Invalid</Checkbox.Label>
      </Checkbox.Root>
    </Stack>
  )
}

```

### Controlled

Use the `checked` and `onCheckedChange` props to control the checkbox state.

```tsx
'use client'
import { useState } from 'react'
import { Checkbox } from '@/components/ui'

export const App = () => {
  const [checked, setChecked] = useState<Checkbox.CheckedState>(false)

  return (
    <Checkbox.Root checked={checked} onCheckedChange={(e) => setChecked(e.checked)}>
      <Checkbox.HiddenInput />
      <Checkbox.Control>
        <Checkbox.Indicator />
      </Checkbox.Control>
      <Checkbox.Label>Label</Checkbox.Label>
    </Checkbox.Root>
  )
}

```

### Label

Here's an example of how to change the label position to the left:

```tsx
import { Checkbox } from '@/components/ui'

export const App = () => {
  return (
    <Checkbox.Root>
      <Checkbox.HiddenInput />
      <Checkbox.Label>Label</Checkbox.Label>
      <Checkbox.Control>
        <Checkbox.Indicator />
      </Checkbox.Control>
    </Checkbox.Root>
  )
}

```

### Indeterminate

Set the `checked` prop to `indeterminate` to show the checkbox in an indeterminate state.

```tsx
'use client'
import { useState } from 'react'
import { Stack } from 'styled-system/jsx'
import { Checkbox } from '@/components/ui'

export const App = () => {
  const initialValues = [
    { label: 'Monday', checked: false, value: 'monday' },
    { label: 'Tuesday', checked: false, value: 'tuesday' },
    { label: 'Wednesday', checked: false, value: 'wednesday' },
    { label: 'Thursday', checked: false, value: 'thursday' },
  ]
  const [values, setValues] = useState(initialValues)

  const allChecked = values.every((value) => value.checked)
  const indeterminate = values.some((value) => value.checked) && !allChecked

  return (
    <Stack gap="4" alignItems="start">
      <Checkbox.Root
        checked={indeterminate ? 'indeterminate' : allChecked}
        onCheckedChange={(e) => {
          setValues((current) => current.map((value) => ({ ...value, checked: !!e.checked })))
        }}
      >
        <Checkbox.HiddenInput />
        <Checkbox.Control>
          <Checkbox.Indicator />
        </Checkbox.Control>
        <Checkbox.Label>Weekdays</Checkbox.Label>
      </Checkbox.Root>
      {values.map((item, index) => (
        <Checkbox.Root
          ms="6"
          key={item.value}
          checked={item.checked}
          onCheckedChange={(e) =>
            setValues((current) => {
              const newValues = [...current]
              if (!newValues[index]) return newValues
              newValues[index] = { ...newValues[index], checked: !!e.checked }
              return newValues
            })
          }
        >
          <Checkbox.HiddenInput />
          <Checkbox.Control>
            <Checkbox.Indicator />
          </Checkbox.Control>
          <Checkbox.Label> {item.label}</Checkbox.Label>
        </Checkbox.Root>
      ))}
    </Stack>
  )
}

```

### Description

Here's an example of how to add some further description to the checkbox:

```tsx
import { Stack } from 'styled-system/jsx'
import { Checkbox, Text } from '@/components/ui'

export const App = () => {
  return (
    <Checkbox.Root alignItems="flex-start">
      <Checkbox.HiddenInput />
      <Checkbox.Control mt="0.5">
        <Checkbox.Indicator />
      </Checkbox.Control>
      <Stack gap="0">
        <Checkbox.Label>I agree to the terms and conditions</Checkbox.Label>
        <Text>By clicking this, you agree to our Terms and Privacy Policy.</Text>
      </Stack>
    </Checkbox.Root>
  )
}

```

### Link

Render an anchor tag within the `Checkbox.Label` to add a link to the label.

```tsx
import { Checkbox, Link } from '@/components/ui'

export const App = () => {
  return (
    <Checkbox.Root>
      <Checkbox.HiddenInput />
      <Checkbox.Control>
        <Checkbox.Indicator />
      </Checkbox.Control>
      <Checkbox.Label>
        I agree to the{' '}
        <Link href="https:/park-ui.com" target="_blank">
          terms and conditions
        </Link>
      </Checkbox.Label>
    </Checkbox.Root>
  )
}

```

### Closed Component

Here's how to setup the avatar for a closed component composition.

```tsx
import { forwardRef } from 'react'
import { VisuallyHidden } from 'styled-system/jsx'
import { Checkbox as StyledCheckbox } from '@/components/ui'

export type { CheckboxCheckedState } from '@ark-ui/react/checkbox'

export interface CheckboxProps extends StyledCheckbox.RootProps {
  inputProps?: StyledCheckbox.HiddenInputProps
}

export const Checkbox = forwardRef<HTMLInputElement, CheckboxProps>(function Checkbox(props, ref) {
  const { children, inputProps, ...rootProps } = props
  return (
    <StyledCheckbox.Root {...rootProps}>
      <StyledCheckbox.HiddenInput ref={ref} {...inputProps} />
      <StyledCheckbox.Control>
        <StyledCheckbox.Indicator />
      </StyledCheckbox.Control>
      {children && <StyledCheckbox.Label>{children}</StyledCheckbox.Label>}
      {props['aria-label'] && (
        <StyledCheckbox.Label asChild>
          <VisuallyHidden>{props['aria-label']}</VisuallyHidden>
        </StyledCheckbox.Label>
      )}
    </StyledCheckbox.Root>
  )
})

```

To use the closed component, simply import and use it like this:

```tsx
<Checkbox>Label</Checkbox>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'sm' | 'md' | 'lg'` |
| `variant` | 'solid' | `'solid' | 'surface' | 'subtle' | 'outline' | 'plain'` |
| `value` | \on\ | `string`<br/>The value of checkbox input. Useful for form submission. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `checked` | - | `CheckedState`<br/>The controlled checked state of the checkbox |
| `defaultChecked` | - | `CheckedState`<br/>The initial checked state of the checkbox when rendered.
Use when you don't need to control the checked state of the checkbox. |
| `disabled` | - | `boolean`<br/>Whether the checkbox is disabled |
| `form` | - | `string`<br/>The id of the form that the checkbox belongs to. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{ root: string; hiddenInput: string; control: string; label: string }>`<br/>The ids of the elements in the checkbox. Useful for composition. |
| `invalid` | - | `boolean`<br/>Whether the checkbox is invalid |
| `name` | - | `string`<br/>The name of the input field in a checkbox.
Useful for form submission. |
| `onCheckedChange` | - | `(details: CheckedChangeDetails) => void`<br/>The callback invoked when the checked state changes. |
| `readOnly` | - | `boolean`<br/>Whether the checkbox is read-only |
| `required` | - | `boolean`<br/>Whether the checkbox is required |

### Group

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultValue` | - | `string[]`<br/>The initial value of `value` when uncontrolled |
| `disabled` | - | `boolean`<br/>If `true`, the checkbox group is disabled |
| `invalid` | - | `boolean`<br/>If `true`, the checkbox group is invalid |
| `name` | - | `string`<br/>The name of the input fields in the checkbox group
(Useful for form submission). |
| `onValueChange` | - | `(value: string[]) => void`<br/>The callback to call when the value changes |
| `readOnly` | - | `boolean`<br/>If `true`, the checkbox group is read-only |
| `value` | - | `string[]`<br/>The controlled value of the checkbox group |

### GroupProvider

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `UseCheckboxGroupContext` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### Indicator

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `indeterminate` | - | `boolean` |