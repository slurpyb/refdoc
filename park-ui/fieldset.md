# Fieldset

A grouping component for organizing related form fields.

```tsx
import { Field, Fieldset, Input } from '@/components/ui'

export const App = () => {
  return (
    <Fieldset.Root>
      <Fieldset.Control>
        <Fieldset.Legend>Contact details</Fieldset.Legend>
        <Fieldset.HelperText>Please provide your contact details below.</Fieldset.HelperText>
      </Fieldset.Control>
      <Fieldset.Content>
        <Field.Root>
          <Field.Label>Name</Field.Label>
          <Input name="name" />
        </Field.Root>
        <Field.Root>
          <Field.Label>Email address</Field.Label>
          <Input name="email" type="email" />
        </Field.Root>
      </Fieldset.Content>
    </Fieldset.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Fieldset component to your project:

```bash
npx @park-ui/cli add fieldset
```

## Usage

```tsx
import { Fieldset } from '@/components/ui'
```

```tsx
<Fieldset.Root>
  <Fieldset.Control>
    <Fieldset.Legend />
    <Fieldset.HelperText />
  </Fieldset.Control>
  <Fieldset.Content />
</Fieldset.Root>
```

## Examples

### Disabled

Use the `disabled` prop to disable the fieldset to disable all input elements within the fieldset.

```tsx
import { Field, Fieldset, Input } from '@/components/ui'

export const App = () => {
  return (
    <Fieldset.Root disabled>
      <Fieldset.Control>
        <Fieldset.Legend>Contact details</Fieldset.Legend>
        <Fieldset.HelperText>Please provide your contact details below.</Fieldset.HelperText>
      </Fieldset.Control>
      <Fieldset.Content>
        <Field.Root>
          <Field.Label>Name</Field.Label>
          <Input name="name" />
        </Field.Root>
        <Field.Root>
          <Field.Label>Email address</Field.Label>
          <Input name="email" type="email" />
        </Field.Root>
      </Fieldset.Content>
    </Fieldset.Root>
  )
}

```

### Invalid

Use the `invalid` prop to mark the fieldset as invalid, which will display the error text. 

```tsx
import { Field, Fieldset, Input } from '@/components/ui'

export const App = () => {
  return (
    <Fieldset.Root invalid>
      <Fieldset.Control>
        <Fieldset.Legend>Shipping details</Fieldset.Legend>
        <Fieldset.ErrorText>Some fields are invalid. Please check them.</Fieldset.ErrorText>
      </Fieldset.Control>
      <Fieldset.Content>
        <Field.Root>
          <Field.Label>Name</Field.Label>
          <Input name="name" defaultValue="Christian Busch" />
        </Field.Root>
        <Field.Root invalid>
          <Field.Label>Email address</Field.Label>
          <Input name="email" type="email" defaultValue="christian@park-ui.com" />
          <Field.ErrorText>The email has already been taken.</Field.ErrorText>
        </Field.Root>
      </Fieldset.Content>
    </Fieldset.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `invalid` | - | `boolean`<br/>Indicates whether the fieldset is invalid. |