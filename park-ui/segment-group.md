# Segment Group

A form input component for selecting one option from a segmented control.

```tsx
import { SegmentGroup } from '@/components/ui'

export const App = () => {
  const items = ['React', 'Solid', 'Svelte', 'Vue']

  return (
    <SegmentGroup.Root defaultValue="React">
      <SegmentGroup.Indicator />
      <SegmentGroup.Items items={items} />
    </SegmentGroup.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Segment-group component to your project:

```bash
npx @park-ui/cli add segment-group
```

## Usage

```tsx
import { SegmentGroup } from '@/components/ui'
```

```tsx
<SegmentGroup.Root>
  <SegmentGroup.Indicator />
  <SegmentGroup.Item>
    <SegmentGroup.ItemText />
    <SegmentGroup.ItemHiddenInput />
  </SegmentGroup.Item>
</SegmentGroup.Root>
```

## Shortcuts

The `SegmentGroup` component also provides a set of shortcuts for common use cases.

### SegmentGroupItems

The `SegmentGroup.Items` shortcut renders a list of items based on the `items` prop:

```tsx
<>
  {items.map((item) => (
    <SegmentGroup.Item key={item.value} value={item.value}>
      <SegmentGroup.ItemText>{item.label}</SegmentGroup.ItemText>
      <SegmentGroup.ItemHiddenInput />
    </SegmentGroup.Item>
  ))}
</>
```

This might be more concise, if you don't need to customize the items:

```tsx
<SegmentGroup.Items items={items} />
```

## Examples

### Sizes

Use the `size` prop to change the size of the segmented group.

```tsx
import { Stack } from 'styled-system/jsx'
import { SegmentGroup } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const

  return (
    <Stack gap="4" alignItems="start">
      {sizes.map((size) => (
        <SegmentGroup.Root key={size} defaultValue="React" size={size}>
          <SegmentGroup.Indicator />
          <SegmentGroup.Items items={items} />
        </SegmentGroup.Root>
      ))}
    </Stack>
  )
}

const items = ['React', 'Solid', 'Svelte', 'Vue']

```

### Fitted

Use the `fitted` prop to make the tabs fit the width of the container.

```tsx
import { SegmentGroup } from '@/components/ui'

export const App = () => {
  const items = ['React', 'Solid', 'Svelte', 'Vue']

  return (
    <SegmentGroup.Root defaultValue="React" fitted>
      <SegmentGroup.Indicator />
      <SegmentGroup.Items items={items} />
    </SegmentGroup.Root>
  )
}

```

### Vertical

By default, the segmented control is horizontal. Set the `orientation` prop to `vertical` to change the orientation of the segmented group.

```tsx
import { SegmentGroup } from '@/components/ui'

export const App = () => {
  const items = ['React', 'Solid', 'Svelte', 'Vue']

  return (
    <SegmentGroup.Root defaultValue="React" orientation="vertical">
      <SegmentGroup.Indicator />
      <SegmentGroup.Items items={items} />
    </SegmentGroup.Root>
  )
}

```

### Icon

Use icons inside the segmented group items.

```tsx
import { Grid2X2Icon, ListIcon, TableIcon } from 'lucide-react'
import { HStack } from 'styled-system/jsx'
import { SegmentGroup } from '@/components/ui'

export const App = () => {
  return (
    <SegmentGroup.Root defaultValue="table">
      <SegmentGroup.Indicator />
      <SegmentGroup.Items
        items={[
          {
            value: 'table',
            label: (
              <HStack>
                <TableIcon />
                Table
              </HStack>
            ),
          },
          {
            value: 'board',
            label: (
              <HStack>
                <Grid2X2Icon />
                Board
              </HStack>
            ),
          },
          {
            value: 'list',
            label: (
              <HStack>
                <ListIcon />
                List
              </HStack>
            ),
          },
        ]}
      />
    </SegmentGroup.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |
| `fitted` | - | `boolean` |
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