# Field

A wrapper component for form inputs with labels and error messages.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root>
      <Field.Label>Email</Field.Label>
      <Input placeholder="Enter your email" />
    </Field.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Field component to your project:

```bash
npx @park-ui/cli add field
```

## Usage

```tsx
import { Field, Input } from '@/components/ui'
```

```tsx
<Field.Root>
  <Field.Label>
    <Field.RequiredIndicator />
  </Field.Label>
  <Input />
  <Field.HelperText />
  <Field.ErrorText />
</Field.Root>
```

## Examples

### Invalid

Pass the `invalid` prop to `Field.Root` and use the `Field.ErrorText` to indicate that the field is invalid.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root invalid>
      <Field.Label>Email</Field.Label>
      <Input placeholder="me@example.com" />
      <Field.ErrorText>This is an error text</Field.ErrorText>
    </Field.Root>
  )
}

```

### HelperText

Use the `Field.HelperText` to add helper text to the field.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root>
      <Field.Label>Email</Field.Label>
      <Input placeholder="me@example.com" />
      <Field.HelperText>This is a helper text</Field.HelperText>
    </Field.Root>
  )
}

```

### Disabled

Use the `disabled` prop to disable the field.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root disabled>
      <Field.Label>Email</Field.Label>
      <Input placeholder="Enter your email" />
      <Field.HelperText>This is a helper text</Field.HelperText>
    </Field.Root>
  )
}

```

### Required

Pass the `required` prop to `Field.Root` and use the `Field.RequiredIndicator` to indicate that the field is required.

```tsx
import { Field, Input } from '@/components/ui'

export const App = () => {
  return (
    <Field.Root required>
      <Field.Label>
        Email
        <Field.RequiredIndicator />
      </Field.Label>
      <Input placeholder="me@example.com" />
    </Field.Root>
  )
}

```

### Closed Component

Here's how to setup the field for a closed component composition.

```tsx
import { forwardRef, type ReactNode } from 'react'
import { Field as StyledField } from '@/components/ui'

export interface FieldProps extends Omit<StyledField.RootProps, 'label'> {
  label?: ReactNode
  helperText?: ReactNode
  errorText?: ReactNode
  optionalText?: ReactNode
}

export const Field = forwardRef<HTMLDivElement, FieldProps>(function Field(props, ref) {
  const { label, children, helperText, errorText, optionalText, ...rest } = props
  return (
    <StyledField.Root ref={ref} {...rest}>
      {label && (
        <StyledField.Label>
          {label}
          <StyledField.RequiredIndicator fallback={optionalText} />
        </StyledField.Label>
      )}
      {children}
      {helperText && <StyledField.HelperText>{helperText}</StyledField.HelperText>}
      <StyledField.ErrorText>{errorText}</StyledField.ErrorText>
    </StyledField.Root>
  )
})

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean`<br/>Indicates whether the field is disabled. |
| `ids` | - | `ElementIds`<br/>The ids of the field parts. |
| `invalid` | - | `boolean`<br/>Indicates whether the field is invalid. |
| `readOnly` | - | `boolean`<br/>Indicates whether the field is read-only. |
| `required` | - | `boolean`<br/>Indicates whether the field is required. |

### RequiredIndicator

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `fallback` | - | `string | number | bigint | boolean | ReactElement<unknown, string | JSXElementConstructor<any>> | Iterable<ReactNode> | ReactPortal | Promise<...>` |

### Textarea

| Prop | Default | Type |
| --- | --- | --- |
| `autoresize` | false | `boolean`<br/>Whether the textarea should autoresize |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |