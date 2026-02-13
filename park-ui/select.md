# Select

A form input component for choosing one option from a dropdown list.

```tsx
'use client'
import { createListCollection } from '@ark-ui/react/collection'
import { Select } from '@/components/ui'

const collection = createListCollection({
  items: ['React', 'Vue', 'Svelte', 'Angular'],
})

export const App = () => {
  return (
    <Select.Root collection={collection} maxW="xs">
      <Select.Label>Framework</Select.Label>
      <Select.Control>
        <Select.Trigger>
          <Select.ValueText placeholder="Select a framework" />
          <Select.IndicatorGroup>
            <Select.Indicator />
          </Select.IndicatorGroup>
        </Select.Trigger>
      </Select.Control>
      <Select.Positioner>
        <Select.Content>
          {collection.items.map((item) => (
            <Select.Item key={item} item={item}>
              <Select.ItemText>{item}</Select.ItemText>
              <Select.ItemIndicator />
            </Select.Item>
          ))}
        </Select.Content>
      </Select.Positioner>
    </Select.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Select component to your project:

```bash
npx @park-ui/cli add select
```

## Usage

```tsx
import { Select } from '@/components/ui'
```

```tsx
<Select.Root>
  <Select.HiddenSelect />
  <Select.Label />
  <Select.Control>
    <Select.Trigger>
      <Select.ValueText />
    </Select.Trigger>
    <Select.IndicatorGroup>
      <Select.Indicator />
      <Select.ClearTrigger />
    </Select.IndicatorGroup>
  </Select.Control>
  <Select.Positioner>
    <Select.Content>
      <Select.Item />
      <Select.ItemGroup>
        <Select.ItemGroupLabel />
        <Select.Item />
      </Select.ItemGroup>
    </Select.Content>
  </Select.Positioner>
</Select.Root>
```


## Examples

### Size

Use the `size` prop to change the size of the select component.

```tsx
'use client'
import { createListCollection } from '@ark-ui/react/collection'
import { Portal } from '@ark-ui/react/portal'
import { Stack } from 'styled-system/jsx'
import { Select } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Select.Root key={size} size={size} collection={frameworks}>
          <Select.HiddenSelect />
          <Select.Label>Label</Select.Label>
          <Select.Control>
            <Select.Trigger>
              <Select.ValueText placeholder="Select framework" />
              <Select.IndicatorGroup>
                <Select.Indicator />
              </Select.IndicatorGroup>
            </Select.Trigger>
          </Select.Control>
          <Portal>
            <Select.Positioner>
              <Select.Content>
                {frameworks.items.map((framework) => (
                  <Select.Item item={framework} key={framework.value}>
                    {framework.label}
                    <Select.ItemIndicator />
                  </Select.Item>
                ))}
              </Select.Content>
            </Select.Positioner>
          </Portal>
        </Select.Root>
      ))}
    </Stack>
  )
}

const frameworks = createListCollection({
  items: [
    { label: 'React.js', value: 'react' },
    { label: 'Vue.js', value: 'vue' },
    { label: 'Angular', value: 'angular' },
    { label: 'Svelte', value: 'svelte' },
  ],
})

```

### Option Group

Use the `Select.ItemGroup` component to group select options.

```tsx
'use client'
import { createListCollection } from '@ark-ui/react/collection'
import { Portal } from '@ark-ui/react/portal'
import { Select } from '@/components/ui'

export const App = () => {
  return (
    <Select.Root collection={collection} maxW="sm">
      <Select.HiddenSelect />
      <Select.Label>Favorite Movie</Select.Label>
      <Select.Control>
        <Select.Trigger>
          <Select.ValueText placeholder="Pick a movie" />
          <Select.IndicatorGroup>
            <Select.Indicator />
          </Select.IndicatorGroup>
        </Select.Trigger>
      </Select.Control>
      <Portal>
        <Select.Positioner>
          <Select.Content>
            {collection.group().map(([category, items]) => (
              <Select.ItemGroup key={category}>
                <Select.ItemGroupLabel>{category}</Select.ItemGroupLabel>
                {items.map((item) => (
                  <Select.Item item={item} key={item.value}>
                    {item.label}
                    <Select.ItemIndicator />
                  </Select.Item>
                ))}
              </Select.ItemGroup>
            ))}
          </Select.Content>
        </Select.Positioner>
      </Portal>
    </Select.Root>
  )
}

const collection = createListCollection({
  items: [
    { label: 'Naruto', value: 'naruto', category: 'Anime' },
    { label: 'One Piece', value: 'one-piece', category: 'Anime' },
    { label: 'Dragon Ball', value: 'dragon-ball', category: 'Anime' },
    {
      label: 'The Shawshank Redemption',
      value: 'the-shawshank-redemption',
      category: 'Movies',
    },
    { label: 'The Godfather', value: 'the-godfather', category: 'Movies' },
    { label: 'The Dark Knight', value: 'the-dark-knight', category: 'Movies' },
  ],
  groupBy: (item) => item.category,
})

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `collection`* | - | `ListCollection<T>`<br/>The collection of items |
| `variant` | 'outline' | `'outline' | 'surface'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |
| `closeOnSelect` | true | `boolean`<br/>Whether the select should close after an item is selected |
| `composite` | true | `boolean`<br/>Whether the select is a composed with other composite widgets like tabs or combobox |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `loopFocus` | false | `boolean`<br/>Whether to loop the keyboard navigation through the options |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultHighlightedValue` | - | `string`<br/>The initial value of the highlighted item when opened.
Use when you don't need to control the highlighted value of the select. |
| `defaultOpen` | - | `boolean`<br/>Whether the select's open state is controlled by the user |
| `defaultValue` | - | `string[]`<br/>The initial default value of the select when rendered.
Use when you don't need to control the value of the select. |
| `deselectable` | - | `boolean`<br/>Whether the value can be cleared by clicking the selected item.

**Note:** this is only applicable for single selection |
| `disabled` | - | `boolean`<br/>Whether the select is disabled |
| `form` | - | `string`<br/>The associate form of the underlying select. |
| `highlightedValue` | - | `string`<br/>The controlled key of the highlighted item |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  content: string
  control: string
  trigger: string
  clearTrigger: string
  label: string
  hiddenSelect: string
  positioner: string
  item: (id: string | number) => string
  itemGroup: (id: string | number) => string
  itemGroupLabel: (id: string | number) => string
}>`<br/>The ids of the elements in the select. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `invalid` | - | `boolean`<br/>Whether the select is invalid |
| `multiple` | - | `boolean`<br/>Whether to allow multiple selection |
| `name` | - | `string`<br/>The `name` attribute of the underlying select. |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onHighlightChange` | - | `(details: HighlightChangeDetails<T>) => void`<br/>The callback fired when the highlighted item changes. |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Function called when the popup is opened |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onSelect` | - | `(details: SelectionDetails) => void`<br/>Function called when an item is selected |
| `onValueChange` | - | `(details: ValueChangeDetails<T>) => void`<br/>The callback fired when the selected item changes. |
| `open` | - | `boolean`<br/>Whether the select menu is open |
| `positioning` | - | `PositioningOptions`<br/>The positioning options of the menu. |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |
| `readOnly` | - | `boolean`<br/>Whether the select is read-only |
| `required` | - | `boolean`<br/>Whether the select is required |
| `scrollToIndexFn` | - | `(details: ScrollToIndexDetails) => void`<br/>Function to scroll to a specific index |
| `value` | - | `string[]`<br/>The controlled keys of the selected items |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `item` | - | `any`<br/>The item to render |
| `persistFocus` | - | `boolean`<br/>Whether hovering outside should clear the highlighted state |

### ValueText

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `placeholder` | - | `string`<br/>Text to display when no value is selected. |