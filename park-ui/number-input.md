# Number Input

A form input component for entering and adjusting numeric values.

```tsx
import { NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="42">
      <NumberInput.Control />
      <NumberInput.Input />
    </NumberInput.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Number-input component to your project:

```bash
npx @park-ui/cli add number-input
```

## Usage

```tsx
import { NumberInput } from '@/components/ui'
```

```tsx
<NumberInput.Root>
  <NumberInput.Label />
  <NumberInput.ValueText />
  <NumberInput.Control>
    <NumberInput.IncrementTrigger />
    <NumberInput.DecrementTrigger />
  </NumberInput.Control>
  <NumberInput.Scrubber />
  <NumberInput.Input />
</NumberInput.Root>
```

:::info

If you prefer a closed component composition, check out the
[snippet below](#closed-component).

:::

## Shortcuts

The `NumberInput` component provides a set of shortcuts for common use cases

### NumberInput.Control

This component renders the `NumberInput.IncrementTrigger` and `NumberInput.DecrementTrigger` within it by default.

Writing this:

```tsx
<NumberInput.Control />
```

is shorthand for writing this if you don't need to customize the triggers:

```tsx
<NumberInput.Control>
  <NumberInput.IncrementTrigger />
  <NumberInput.DecrementTrigger />
</NumberInput.Control>
```

## Examples

### Sizes

Pass the `size` prop to change the size of the number input.

```tsx
import { Stack } from 'styled-system/jsx'
import { NumberInput } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <NumberInput.Root key={size} size={size} defaultValue="42">
          <NumberInput.Control />
          <NumberInput.Input />
        </NumberInput.Root>
      ))}
    </Stack>
  )
}

```

### Formatting

Pass the `formatOptions` prop to format the number input value. The value of this maps to `Intl.NumberFormatOptions` and is applied based on the current locale.

```tsx
import { Stack } from 'styled-system/jsx'
import { NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4">
      <NumberInput.Root
        defaultValue="5"
        step={0.01}
        formatOptions={{
          style: 'percent',
        }}
      >
        <NumberInput.Control />
        <NumberInput.Input />
      </NumberInput.Root>

      <NumberInput.Root
        defaultValue="45"
        formatOptions={{
          style: 'currency',
          currency: 'EUR',
          currencyDisplay: 'code',
          currencySign: 'accounting',
        }}
      >
        <NumberInput.Control />
        <NumberInput.Input />
      </NumberInput.Root>

      <NumberInput.Root
        defaultValue="4"
        formatOptions={{
          style: 'unit',
          unit: 'inch',
          unitDisplay: 'long',
        }}
      >
        <NumberInput.Control />
        <NumberInput.Input />
      </NumberInput.Root>
    </Stack>
  )
}

```

### Min and Max

Pass the `min` and `max` props  to set the minimum and maximum values of the number input.

If value entered is less than `min` or greater than `max`, the value will be clamped to the nearest boundary on blur, or enter key press.

```tsx
import { NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="42" min={5} max={50}>
      <NumberInput.Control />
      <NumberInput.Input />
    </NumberInput.Root>
  )
}

```

### Step

Pass the `step` prop  to change the increment or decrement interval of the number input.

```tsx
import { NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="2" step={3}>
      <NumberInput.Control />
      <NumberInput.Input />
    </NumberInput.Root>
  )
}

```


### Controlled

Pass the `value` and `onValueChange` props to control the value of the number input.

```tsx
'use client'
import { useState } from 'react'
import { NumberInput } from '@/components/ui'

export const App = () => {
  const [value, setValue] = useState('10')
  return (
    <NumberInput.Root value={value} onValueChange={(e) => setValue(e.value)}>
      <NumberInput.Control />
      <NumberInput.Input />
    </NumberInput.Root>
  )
}

```

### Mouse Wheel

Pass the `allowMouseWheel` prop to enable or disable the mouse wheel to change the value of the number input.

```tsx
import { NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="42" allowMouseWheel>
      <NumberInput.Control />
      <NumberInput.Input />
    </NumberInput.Root>
  )
}

```

### Disabled

Pass the `disabled` prop  to disable the number input.

```tsx
import { NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="42" disabled>
      <NumberInput.Control />
      <NumberInput.Input />
    </NumberInput.Root>
  )
}

```

### Invalid

Use the `Field` component and the `invalid` prop to indicate that the number input is invalid.

```tsx
import { Field, NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root invalid>
      <Field.Label>Quantity</Field.Label>
      <NumberInput.Root defaultValue="42">
        <NumberInput.Control />
        <NumberInput.Input />
      </NumberInput.Root>
      <Field.ErrorText>The entry is invalid</Field.ErrorText>
    </Field.Root>
  )
}

```

### Helper Text

Compose the `Field` and `Field.HelperText` components to add helper text to the number input.

```tsx
import { Field, NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root>
      <Field.Label>Quantity</Field.Label>
      <NumberInput.Root defaultValue="42" min={5} max={50}>
        <NumberInput.Control />
        <NumberInput.Input />
      </NumberInput.Root>
      <Field.HelperText>Please enter a number between 5 and 50</Field.HelperText>
    </Field.Root>
  )
}

```

### Element

Here's an example of how to compose the number input with the input group component to add an element on either the left or right.

```tsx
import { DollarSignIcon } from 'lucide-react'
import { InputGroup, NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="42">
      <NumberInput.Control />
      <InputGroup startElement={<DollarSignIcon />}>
        <NumberInput.Input />
      </InputGroup>
    </NumberInput.Root>
  )
}

```

### Scrubber

Use the `NumberInput.Scrubber` component to make the number input supports scrubber interactions.

```tsx
import { ArrowLeftRightIcon } from 'lucide-react'
import { InputGroup, NumberInput } from '@/components/ui'

export const App = () => {
  return (
    <NumberInput.Root defaultValue="42">
      <NumberInput.Control />
      <InputGroup
        startElement={
          <NumberInput.Scrubber pointerEvents="auto">
            <ArrowLeftRightIcon />
          </NumberInput.Scrubber>
        }
      >
        <NumberInput.Input />
      </InputGroup>
    </NumberInput.Root>
  )
}

```


### Closed Component

Here is an example of how to use the `NumberInput` component in a closed manner.

```tsx
import { forwardRef, type InputHTMLAttributes, type RefObject } from 'react'
import { NumberInput as StyledNumberInput } from '@/components/ui'

export interface NumberInputProps extends StyledNumberInput.RootProps {
  rootRef?: RefObject<HTMLDivElement | null>
  inputProps?: InputHTMLAttributes<HTMLInputElement>
}

export const NumberInput = forwardRef<HTMLInputElement, NumberInputProps>(
  function NumberInput(props, ref) {
    const { inputProps, rootRef, ...rest } = props
    return (
      <StyledNumberInput.Root ref={rootRef} {...rest}>
        <StyledNumberInput.Control />
        <StyledNumberInput.Input ref={ref} {...inputProps} />
      </StyledNumberInput.Root>
    )
  },
)

```

and use it like this:

```tsx
<NumberInput defaultValue="42" />
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'sm' | 'md' | 'lg' | 'xl'` |
| `variant` | 'outline' | `'outline' | 'surface'` |
| `allowOverflow` | true | `boolean`<br/>Whether to allow the value overflow the min/max range |
| `clampValueOnBlur` | true | `boolean`<br/>Whether to clamp the value when the input loses focus (blur) |
| `focusInputOnChange` | true | `boolean`<br/>Whether to focus input when the value changes |
| `inputMode` | \decimal\ | `InputMode`<br/>Hints at the type of data that might be entered by the user. It also determines
the type of keyboard shown to the user on mobile devices |
| `locale` | \en-US\ | `string`<br/>The current locale. Based on the BCP 47 definition. |
| `max` | Number.MAX_SAFE_INTEGER | `number`<br/>The maximum value of the number input |
| `min` | Number.MIN_SAFE_INTEGER | `number`<br/>The minimum value of the number input |
| `pattern` | \-?[0-9]*(.[0-9]+)?\ | `string`<br/>The pattern used to check the <input> element's value against |
| `spinOnPress` | true | `boolean`<br/>Whether to spin the value when the increment/decrement button is pressed |
| `step` | 1 | `number`<br/>The amount to increment or decrement the value by |
| `allowMouseWheel` | - | `boolean`<br/>Whether to allow mouse wheel to change the value |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultValue` | - | `string`<br/>The initial value of the input when rendered.
Use when you don't need to control the value of the input. |
| `disabled` | - | `boolean`<br/>Whether the number input is disabled. |
| `form` | - | `string`<br/>The associate form of the input element. |
| `formatOptions` | - | `NumberFormatOptions`<br/>The options to pass to the `Intl.NumberFormat` constructor |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  label: string
  input: string
  incrementTrigger: string
  decrementTrigger: string
  scrubber: string
}>`<br/>The ids of the elements in the number input. Useful for composition. |
| `invalid` | - | `boolean`<br/>Whether the number input value is invalid. |
| `name` | - | `string`<br/>The name attribute of the number input. Useful for form submission. |
| `onFocusChange` | - | `(details: FocusChangeDetails) => void`<br/>Function invoked when the number input is focused |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function invoked when the value changes |
| `onValueInvalid` | - | `(details: ValueInvalidDetails) => void`<br/>Function invoked when the value overflows or underflows the min/max range |
| `readOnly` | - | `boolean`<br/>Whether the number input is readonly |
| `required` | - | `boolean`<br/>Whether the number input is required |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `value` | - | `string`<br/>The controlled value of the input |