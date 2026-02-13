# Pin Input

A form input component for entering PIN codes and verification codes.

```tsx
import { PinInput } from '@/components/ui'

export const App = () => {
  return (
    <PinInput.Root>
      <PinInput.HiddenInput />
      <PinInput.Control>
        <PinInput.Input index={0} />
        <PinInput.Input index={1} />
        <PinInput.Input index={2} />
        <PinInput.Input index={3} />
      </PinInput.Control>
    </PinInput.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Pin-input component to your project:

```bash
npx @park-ui/cli add pin-input
```

## Usage

```tsx
import { PinInput } from '@/components/ui'
```

```tsx
<PinInput.Root>
  <PinInput.HiddenInput />
  <PinInput.Control>
    <PinInput.Input />
  </PinInput.Control>
</PinInput.Root>
```

:::info

If you prefer a closed component composition, check out the [snippet below](#closed-component).

:::

## Examples

### Sizes

Pass the `size` prop to change the size of the pin input component.

```tsx
import { Stack } from 'styled-system/jsx'
import { PinInput } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg', 'xl'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <PinInput.Root key={size} size={size}>
          <PinInput.HiddenInput />
          <PinInput.Control>
            <PinInput.Input index={0} />
            <PinInput.Input index={1} />
            <PinInput.Input index={2} />
            <PinInput.Input index={3} />
          </PinInput.Control>
        </PinInput.Root>
      ))}
    </Stack>
  )
}

```

### Variants

Pass the `variant` prop to change the visual style of the pin input component.

```tsx
import { Stack } from 'styled-system/jsx'
import { PinInput } from '@/components/ui'

export const App = () => {
  const variants = ['outline', 'subtle', 'flushed'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <PinInput.Root key={variant} variant={variant}>
          <PinInput.HiddenInput />
          <PinInput.Control>
            <PinInput.Input index={0} />
            <PinInput.Input index={1} />
            <PinInput.Input index={2} />
            <PinInput.Input index={3} />
          </PinInput.Control>
        </PinInput.Root>
      ))}
    </Stack>
  )
}

```

### One time code

Pass the `otp` prop to make the pin input component behave like a one-time code input. This helps improve the user experience when entering OTP codes.

```tsx
import { PinInput } from '@/components/ui'

export const App = () => {
  return (
    <PinInput.Root otp>
      <PinInput.HiddenInput />
      <PinInput.Control>
        <PinInput.Input index={0} />
        <PinInput.Input index={1} />
        <PinInput.Input index={2} />
        <PinInput.Input index={3} />
      </PinInput.Control>
    </PinInput.Root>
  )
}

```

### Mask

Pass the `mask` prop to obscure the entered pin code.

```tsx
import { PinInput } from '@/components/ui'

export const App = () => {
  return (
    // @ts-expect-error TODO fix PinInput types
    <PinInput.Root mask>
      <PinInput.HiddenInput />
      <PinInput.Control>
        <PinInput.Input index={0} />
        <PinInput.Input index={1} />
        <PinInput.Input index={2} />
        <PinInput.Input index={3} />
      </PinInput.Control>
    </PinInput.Root>
  )
}

```

### Placeholder

Pass the `placeholder` prop to add a placeholder to the pin input.

```tsx
import { PinInput } from '@/components/ui'

export const App = () => {
  return (
    <PinInput.Root placeholder="❤️">
      <PinInput.HiddenInput />
      <PinInput.Control>
        <PinInput.Input index={0} />
        <PinInput.Input index={1} />
        <PinInput.Input index={2} />
        <PinInput.Input index={3} />
      </PinInput.Control>
    </PinInput.Root>
  )
}

```

### Field

Here's an example of how to compose the `Field` and the `PinInput` components.

```tsx
import { Field, PinInput } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root>
      <Field.Label>Pin</Field.Label>
      <PinInput.Root>
        <PinInput.HiddenInput />
        <PinInput.Control>
          <PinInput.Input index={0} />
          <PinInput.Input index={1} />
          <PinInput.Input index={2} />
          <PinInput.Input index={3} />
        </PinInput.Control>
      </PinInput.Root>
      <Field.HelperText>Enter the 4-digit pin sent to your email address.</Field.HelperText>
    </Field.Root>
  )
}

```

### Controlled

Pass the `value` and `onValueChange` props to  to control the value of the pin input.

```tsx
'use client'
import { useState } from 'react'
import { PinInput } from '@/components/ui'

export const App = () => {
  const [value, setValue] = useState(['', '', '', ''])
  return (
    <PinInput.Root value={value} onValueChange={(e) => setValue(e.value)}>
      <PinInput.HiddenInput />
      <PinInput.Control>
        <PinInput.Input index={0} />
        <PinInput.Input index={1} />
        <PinInput.Input index={2} />
        <PinInput.Input index={3} />
      </PinInput.Control>
    </PinInput.Root>
  )
}

```

### Alphanumeric

Pass the `type` prop to allow the user to enter alphanumeric characters.

<ComponentExample name="alphanumeric" />

### Closed Component

Here's how to setup the Pin input for a closed component composition.

```tsx
'use client'
import { forwardRef, type InputHTMLAttributes, type RefObject } from 'react'
import { Group, PinInput as StyledPinInput } from '@/components/ui'

export interface PinInputProps extends StyledPinInput.RootProps {
  rootRef?: RefObject<HTMLDivElement | null>
  count?: number
  inputProps?: InputHTMLAttributes<HTMLInputElement>
  attached?: boolean
}

export const PinInput = forwardRef<HTMLInputElement, PinInputProps>(function PinInput(props, ref) {
  const { count = 4, inputProps, rootRef, attached, ...rest } = props
  return (
    <StyledPinInput.Root ref={rootRef} {...rest}>
      <StyledPinInput.HiddenInput ref={ref} {...inputProps} />
      <StyledPinInput.Control>
        <Group attached={attached}>
          {Array.from({ length: count }).map((_, index) => (
            <StyledPinInput.Input key={index} index={index} />
          ))}
        </Group>
      </StyledPinInput.Control>
    </StyledPinInput.Root>
  )
})

```

And use it like this:

```tsx
<PinInput mask />
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |
| `variant` | 'outline' | `'outline' | 'subtle' | 'flushed'` |
| `placeholder` | \○\ | `string`<br/>The placeholder text for the input |
| `type` | \numeric\ | `'numeric' | 'alphanumeric' | 'alphabetic'`<br/>The type of value the pin-input should allow |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `autoFocus` | - | `boolean`<br/>Whether to auto-focus the first input. |
| `blurOnComplete` | - | `boolean`<br/>Whether to blur the input when the value is complete |
| `count` | - | `number`<br/>The number of inputs to render to improve SSR aria attributes.
This will be required in next major version. |
| `defaultValue` | - | `string[]`<br/>The initial value of the the pin input when rendered.
Use when you don't need to control the value of the pin input. |
| `disabled` | - | `boolean`<br/>Whether the inputs are disabled |
| `form` | - | `string`<br/>The associate form of the underlying input element. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  hiddenInput: string
  label: string
  control: string
  input: (id: string) => string
}>`<br/>The ids of the elements in the pin input. Useful for composition. |
| `invalid` | - | `boolean`<br/>Whether the pin input is in the invalid state |
| `mask` | - | `boolean`<br/>If `true`, the input's value will be masked just like `type=password` |
| `name` | - | `string`<br/>The name of the input element. Useful for form submission. |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function called on input change |
| `onValueComplete` | - | `(details: ValueChangeDetails) => void`<br/>Function called when all inputs have valid values |
| `onValueInvalid` | - | `(details: ValueInvalidDetails) => void`<br/>Function called when an invalid value is entered |
| `otp` | - | `boolean`<br/>If `true`, the pin input component signals to its fields that they should
use `autocomplete="one-time-code"`. |
| `pattern` | - | `string`<br/>The regular expression that the user-entered input value is checked against. |
| `readOnly` | - | `boolean`<br/>Whether the pin input is in the valid state |
| `required` | - | `boolean`<br/>Whether the pin input is required |
| `selectOnFocus` | - | `boolean`<br/>Whether to select input value when input is focused |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `value` | - | `string[]`<br/>The controlled value of the the pin input. |

### Input

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `number` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |