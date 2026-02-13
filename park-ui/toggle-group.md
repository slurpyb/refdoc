# Toggle Group

A form input component for selecting multiple options from a set.

```tsx
import { AlignCenterIcon, AlignJustifyIcon, AlignLeftIcon, AlignRightIcon } from 'lucide-react'
import { ButtonGroup, IconButton, ToggleGroup } from '@/components/ui'

export const App = () => {
  return (
    <ToggleGroup.Root defaultValue={['left']} asChild>
      <ButtonGroup variant="outline" attached>
        <ToggleGroup.Item value="left" asChild>
          <IconButton aria-label="Align Left">
            <AlignLeftIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="center" asChild>
          <IconButton aria-label="Align Center">
            <AlignCenterIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="right" asChild>
          <IconButton aria-label="Align Right">
            <AlignRightIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="justify" asChild>
          <IconButton aria-label="Align Justify">
            <AlignJustifyIcon />
          </IconButton>
        </ToggleGroup.Item>
      </ButtonGroup>
    </ToggleGroup.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Toggle-group component to your project:

```bash
npx @park-ui/cli add toggle-group
```

## Usage

```tsx
import { ToggleGroup } from '@/components/ui'
```

```tsx
<ToggleGroup.Root>
  <ToggleGroup.Item />
</ToggleGroup.Root>
```

## Examples

### Multiple

Use the `multiple` prop to allow multiple items to be selected at once.

```tsx
import { BoldIcon, ItalicIcon, UnderlineIcon } from 'lucide-react'
import { ButtonGroup, IconButton, ToggleGroup } from '@/components/ui'

export const App = () => {
  return (
    <ToggleGroup.Root defaultValue={['bold', 'underline']} multiple asChild>
      <ButtonGroup variant="outline" attached>
        <ToggleGroup.Item value="bold" asChild>
          <IconButton aria-label="Toggle Bold">
            <BoldIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="italic" asChild>
          <IconButton aria-label="Toggle Italic">
            <ItalicIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="underline" asChild>
          <IconButton aria-label="Toggle Underline">
            <UnderlineIcon />
          </IconButton>
        </ToggleGroup.Item>
      </ButtonGroup>
    </ToggleGroup.Root>
  )
}

```

### Toolbar

Here is an a toggle group used as a toolbar with icon buttons.

```tsx
import { AlignCenterIcon, AlignJustifyIcon, AlignLeftIcon, AlignRightIcon } from 'lucide-react'
import { ButtonGroup, IconButton, ToggleGroup } from '@/components/ui'

export const App = () => {
  return (
    <ToggleGroup.Root defaultValue={['left']} variant="outline" asChild>
      <ButtonGroup variant="plain" size="sm">
        <ToggleGroup.Item value="left" asChild>
          <IconButton aria-label="Align Left">
            <AlignLeftIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="center" asChild>
          <IconButton aria-label="Align Center">
            <AlignCenterIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="right" asChild>
          <IconButton aria-label="Align Right">
            <AlignRightIcon />
          </IconButton>
        </ToggleGroup.Item>
        <ToggleGroup.Item value="justify" asChild>
          <IconButton aria-label="Align Justify">
            <AlignJustifyIcon />
          </IconButton>
        </ToggleGroup.Item>
      </ButtonGroup>
    </ToggleGroup.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `deselectable` | true | `boolean`<br/>Whether the toggle group allows empty selection.
**Note:** This is ignored if `multiple` is `true`. |
| `loopFocus` | true | `boolean`<br/>Whether to loop focus inside the toggle group. |
| `orientation` | \horizontal\ | `Orientation`<br/>The orientation of the toggle group. |
| `rovingFocus` | true | `boolean`<br/>Whether to use roving tab index to manage focus. |
| `variant` | - | `'outline'` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultValue` | - | `string[]`<br/>The initial selected value of the toggle group when rendered.
Use when you don't need to control the selected value of the toggle group. |
| `disabled` | - | `boolean`<br/>Whether the toggle is disabled. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{ root: string; item: (value: string) => string }>`<br/>The ids of the elements in the toggle. Useful for composition. |
| `multiple` | - | `boolean`<br/>Whether to allow multiple toggles to be selected. |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function to call when the toggle is clicked. |
| `value` | - | `string[]`<br/>The controlled selected value of the toggle group. |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean` |