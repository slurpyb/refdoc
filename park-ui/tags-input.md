# Tags Input

A form control for adding and removing multiple tags or labels.

```tsx
import { Span, TagsInput } from '@/components/ui'

export const App = () => {
  return (
    <TagsInput.Root defaultValue={['React', 'Solid', 'Vue']}>
      <TagsInput.Label>Tags</TagsInput.Label>
      <TagsInput.Control>
        <TagsInput.Items />
        <TagsInput.Input placeholder="Add tag..." />
      </TagsInput.Control>
      <Span textStyle="xs" color="fg.muted" ms="auto">
        Press Enter or Return to add tag
      </Span>
    </TagsInput.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Tags-input component to your project:

```bash
npx @park-ui/cli add tags-input
```

## Usage

```tsx
import { TagsInput } from '@/components/ui'
```

```tsx
<TagsInput.Root>
  <TagsInput.Label />
  <TagsInput.Control>
    <TagsInput.Item>
      <TagsInput.ItemPreview>
        <TagsInput.ItemText />
        <TagsInput.ItemDeleteTrigger />
      </TagsInput.ItemPreview>
      <TagsInput.ItemInput />
    </TagsInput.Item>
    <TagsInput.Input />
  </TagsInput.Control>
</TagsInput.Root>
```


## Shortcuts

The `TagsInput` component also provides a set of shortcuts for common use cases.

### TagsInputItems

The `TagsInputItems` shortcut renders all tag items automatically based on the current value.

```tsx
<TagsInput.Context>
  {({ value }) =>
    value.map((tag, index) => (
      <TagsInput.Item key={index} index={index} value={tag}>
        <TagsInput.ItemPreview>
          <TagsInput.ItemText>{tag}</TagsInput.ItemText>
          <TagsInput.ItemDeleteTrigger />
        </TagsInput.ItemPreview>
        <TagsInput.ItemInput />
      </TagsInput.Item>
    ))
  }
</TagsInput.Context>
```

This might be more concise, if you don't need to customize the items:

```tsx
<TagsInput.Items />
```

## Examples

### Sizes

Use the `size` prop to adjust the size of the tags input.

```tsx
import { Stack } from 'styled-system/jsx'
import { TagsInput } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <TagsInput.Root key={size} size={size} defaultValue={['React', 'Solid', 'Vue']}>
          <TagsInput.Label>Tags</TagsInput.Label>
          <TagsInput.Control>
            <TagsInput.Items />
            <TagsInput.Input placeholder="Add tag..." />
          </TagsInput.Control>
        </TagsInput.Root>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the visual style of the tags input.

```tsx
import { Stack } from 'styled-system/jsx'
import { TagsInput } from '@/components/ui'

export const App = () => {
  const variants = ['outline', 'subtle', 'surface'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <TagsInput.Root key={variant} variant={variant} defaultValue={['React', 'Solid', 'Vue']}>
          <TagsInput.Label>Tags</TagsInput.Label>
          <TagsInput.Control>
            <TagsInput.Items />
            <TagsInput.Input placeholder="Add tag..." />
          </TagsInput.Control>
        </TagsInput.Root>
      ))}
    </Stack>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'outline' | `'outline' | 'subtle' | 'surface'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg'` |
| `addOnPaste` | false | `boolean`<br/>Whether to add a tag when you paste values into the tag input |
| `delimiter` | \,\ | `string | RegExp`<br/>The character that serves has:
- event key to trigger the addition of a new tag
- character used to split tags when pasting into the input |
| `editable` | true | `boolean`<br/>Whether a tag can be edited after creation, by pressing `Enter` or double clicking. |
| `max` | Infinity | `number`<br/>The max number of tags |
| `allowOverflow` | - | `boolean`<br/>Whether to allow tags to exceed max. In this case,
we'll attach `data-invalid` to the root |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `autoFocus` | - | `boolean`<br/>Whether the input should be auto-focused |
| `blurBehavior` | - | `'clear' | 'add'`<br/>The behavior of the tags input when the input is blurred
- `"add"`: add the input value as a new tag
- `"clear"`: clear the input value |
| `defaultInputValue` | - | `string`<br/>The initial tag input value when rendered.
Use when you don't need to control the tag input value. |
| `defaultValue` | - | `string[]`<br/>The initial tag value when rendered.
Use when you don't need to control the tag value. |
| `disabled` | - | `boolean`<br/>Whether the tags input should be disabled |
| `form` | - | `string`<br/>The associate form of the underlying input element. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  input: string
  hiddenInput: string
  clearBtn: string
  label: string
  control: string
  item: (opts: ItemProps) => string
  itemDeleteTrigger: (opts: ItemProps) => string
  itemInput: (opts: ItemProps) => string
}>`<br/>The ids of the elements in the tags input. Useful for composition. |
| `inputValue` | - | `string`<br/>The controlled tag input's value |
| `invalid` | - | `boolean`<br/>Whether the tags input is invalid |
| `maxLength` | - | `number`<br/>The max length of the input. |
| `name` | - | `string`<br/>The name attribute for the input. Useful for form submissions |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onHighlightChange` | - | `(details: HighlightChangeDetails) => void`<br/>Callback fired when a tag is highlighted by pointer or keyboard navigation |
| `onInputValueChange` | - | `(details: InputValueChangeDetails) => void`<br/>Callback fired when the input value is updated |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Callback fired when the tag values is updated |
| `onValueInvalid` | - | `(details: ValidityChangeDetails) => void`<br/>Callback fired when the max tag count is reached or the `validateTag` function returns `false` |
| `readOnly` | - | `boolean`<br/>Whether the tags input should be read-only |
| `required` | - | `boolean`<br/>Whether the tags input is required |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `validate` | - | `(details: ValidateArgs) => boolean`<br/>Returns a boolean that determines whether a tag can be added.
Useful for preventing duplicates or invalid tag values. |
| `value` | - | `string[]`<br/>The controlled tag value |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `string | number` |
| `value`* | - | `string` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean` |