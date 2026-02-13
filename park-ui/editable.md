# Editable

A component for inline text editing with confirmation controls.

```tsx
import { Editable } from '@/components/ui'

export const App = () => {
  return (
    <Editable.Root defaultValue="Click to edit">
      <Editable.Preview />
      <Editable.Input />
    </Editable.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Editable component to your project:

```bash
npx @park-ui/cli add editable
```

## Usage

```tsx
import { Editable } from '@/components/ui'
```

```tsx
<Editable.Root>
  <Editable.Preview />
  <Editable.Input />
</Editable.Root>
```

## Examples

### Sizes

Use the `size` prop to change the size of the editable.

```tsx
import { Stack } from 'styled-system/jsx'
import { Editable } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Editable.Root key={size} defaultValue="Click to edit" size={size}>
          <Editable.Preview />
          <Editable.Input />
        </Editable.Root>
      ))}
    </Stack>
  )
}

```

### Double Click

Use the `activationMode` prop to make the content editable when users double click.

```tsx
import { Editable } from '@/components/ui'

export const App = () => {
  return (
    <Editable.Root defaultValue="Double click to edit" activationMode="dblclick">
      <Editable.Preview />
      <Editable.Input />
    </Editable.Root>
  )
}

```

### With Controls

Add controls such as "edit", "cancel" and "submit" to `Editable` for better user experience.

```tsx
import { CheckIcon, EditIcon, XIcon } from 'lucide-react'
import { ButtonGroup, Editable, IconButton } from '@/components/ui'

export const App = () => {
  return (
    <Editable.Root defaultValue="Click to edit" size="sm">
      <Editable.Preview />
      <Editable.Input />
      <Editable.Control>
        <Editable.EditTrigger asChild>
          <IconButton variant="plain" size="sm" colorPalette="gray">
            <EditIcon />
          </IconButton>
        </Editable.EditTrigger>
        <ButtonGroup variant="outline" size="sm">
          <Editable.CancelTrigger asChild>
            <IconButton colorPalette="gray">
              <XIcon />
            </IconButton>
          </Editable.CancelTrigger>
          <Editable.SubmitTrigger asChild>
            <IconButton colorPalette="gray">
              <CheckIcon />
            </IconButton>
          </Editable.SubmitTrigger>
        </ButtonGroup>
      </Editable.Control>
    </Editable.Root>
  )
}

```

### Controlled

Use the `value` and `onValueChange` props to control the editable component.

```tsx
'use client'
import { useState } from 'react'
import { Editable } from '@/components/ui'

export const App = () => {
  const [name, setName] = useState('')
  return (
    <Editable.Root value={name} onValueChange={(e) => setName(e.value)} placeholder="Click to edit">
      <Editable.Preview />
      <Editable.Input />
    </Editable.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'2xs' | 'xs' | 'sm' | 'md' | 'lg'` |
| `activationMode` | \focus\ | `ActivationMode`<br/>The activation mode for the preview element.

- "focus" - Enter edit mode when the preview is focused
- "dblclick" - Enter edit mode when the preview is double-clicked
- "click" - Enter edit mode when the preview is clicked
- "none" - Edit can be triggered programmatically only |
| `selectOnFocus` | true | `boolean`<br/>Whether to select the text in the input when it is focused. |
| `submitMode` | \both\ | `SubmitMode`<br/>The action that triggers submit in the edit mode:

- "enter" - Trigger submit when the enter key is pressed
- "blur" - Trigger submit when the editable is blurred
- "none" - No action will trigger submit. You need to use the submit button
- "both" - Pressing `Enter` and blurring the input will trigger submit |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `autoResize` | - | `boolean`<br/>Whether the editable should auto-resize to fit the content. |
| `defaultEdit` | - | `boolean`<br/>Whether the editable is in edit mode by default. |
| `defaultValue` | - | `string`<br/>The initial value of the editable when rendered.
Use when you don't need to control the value of the editable. |
| `disabled` | - | `boolean`<br/>Whether the editable is disabled. |
| `edit` | - | `boolean`<br/>Whether the editable is in edit mode. |
| `finalFocusEl` | - | `() => HTMLElement | null`<br/>The element to receive focus when the editable is closed. |
| `form` | - | `string`<br/>The associate form of the underlying input. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  area: string
  label: string
  preview: string
  input: string
  control: string
  submitTrigger: string
  cancelTrigger: string
  editTrigger: string
}>`<br/>The ids of the elements in the editable. Useful for composition. |
| `invalid` | - | `boolean`<br/>Whether the input's value is invalid. |
| `maxLength` | - | `number`<br/>The maximum number of characters allowed in the editable |
| `name` | - | `string`<br/>The name attribute of the editable component. Used for form submission. |
| `onEditChange` | - | `(details: EditChangeDetails) => void`<br/>Function to call when the edit mode changes. |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function to call when the value changes. |
| `onValueCommit` | - | `(details: ValueChangeDetails) => void`<br/>Function to call when the value is committed. |
| `onValueRevert` | - | `(details: ValueChangeDetails) => void`<br/>Function to call when the value is reverted. |
| `placeholder` | - | `string | { edit: string; preview: string }`<br/>The placeholder text for the editable. |
| `readOnly` | - | `boolean`<br/>Whether the editable is read-only. |
| `required` | - | `boolean`<br/>Whether the editable is required. |
| `translations` | - | `IntlTranslations`<br/>The translations for the editable. |
| `value` | - | `string`<br/>The controlled value of the editable. |