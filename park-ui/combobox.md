# Combobox

A searchable dropdown component combining input and selection features.

```tsx
'use client'
import { useListCollection } from '@ark-ui/react/collection'
import { useFilter } from '@ark-ui/react/locale'
import { Portal } from '@ark-ui/react/portal'
import { Combobox } from '@/components/ui'

export const App = () => {
  const { contains } = useFilter({ sensitivity: 'base' })

  const { collection, filter } = useListCollection({
    initialItems: frameworks,
    filter: contains,
  })

  return (
    <Combobox.Root collection={collection} onInputValueChange={(e) => filter(e.inputValue)}>
      <Combobox.Label>Framework</Combobox.Label>
      <Combobox.Control>
        <Combobox.Input placeholder="Type to search" />
        <Combobox.IndicatorGroup>
          <Combobox.ClearTrigger />
          <Combobox.Trigger />
        </Combobox.IndicatorGroup>
      </Combobox.Control>
      <Portal>
        <Combobox.Positioner>
          <Combobox.Content>
            <Combobox.Empty>No items found</Combobox.Empty>
            {collection.items.map((item) => (
              <Combobox.Item item={item} key={item.value}>
                {item.label}
                <Combobox.ItemIndicator />
              </Combobox.Item>
            ))}
          </Combobox.Content>
        </Combobox.Positioner>
      </Portal>
    </Combobox.Root>
  )
}

const frameworks = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
  { label: 'Angular', value: 'angular' },
  { label: 'Svelte', value: 'svelte' },
  { label: 'Preact', value: 'preact' },
  { label: 'Qwik', value: 'qwik' },
  { label: 'Lit', value: 'lit' },
  { label: 'Alpine.js', value: 'alpinejs' },
  { label: 'Ember', value: 'ember' },
  { label: 'Next.js', value: 'nextjs' },
]

```

## Installation

Use the Park UI CLI to add the Combobox component to your project:

```bash
npx @park-ui/cli add combobox
```

## Usage

```tsx
import { Combobox } from '@/components/ui'
```

```tsx
<Combobox.Root>
  <Combobox.Label />
  <Combobox.Control>
    <Combobox.Input />
    <Combobox.IndicatorGroup>
      <Combobox.ClearTrigger />
      <Combobox.Trigger />
    </Combobox.IndicatorGroup>
  </Combobox.Control>
  <Combobox.Positioner>
    <Combobox.Content>
      <Combobox.Empty />
      <Combobox.Item />
      <Combobox.ItemGroup>
        <Combobox.ItemGroupLabel />
        <Combobox.Item />
      </Combobox.ItemGroup>
    </Combobox.Content>
  </Combobox.Positioner>
</Combobox.Root>
```

To setup combobox, you might need to import the following hooks:

- `useListCollection`: Used to manage the list of items in the combobox, providing helpful methods for filtering and mutating the list.
- `useFilter`: Used to provide the filtering logic for the combobox based on [`Intl.Collator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator) APIs.

## Examples

### Sizes

Use the `size` prop to adjust the size of the combobox.

```tsx
'use client'
import { useListCollection } from '@ark-ui/react/collection'
import { useFilter } from '@ark-ui/react/locale'
import { Portal } from '@ark-ui/react/portal'
import { Stack } from 'styled-system/jsx'
import { Combobox } from '@/components/ui'

export const App = () => {
  const { contains } = useFilter({ sensitivity: 'base' })

  const { collection, filter } = useListCollection({
    initialItems: frameworks,
    filter: contains,
  })

  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const

  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Combobox.Root
          collection={collection}
          onInputValueChange={(e) => filter(e.inputValue)}
          key={size}
          size={size}
        >
          <Combobox.Label>Framework</Combobox.Label>
          <Combobox.Control>
            <Combobox.Input placeholder="Type to search" />
            <Combobox.IndicatorGroup>
              <Combobox.ClearTrigger />
              <Combobox.Trigger />
            </Combobox.IndicatorGroup>
          </Combobox.Control>
          <Portal>
            <Combobox.Positioner>
              <Combobox.Content>
                <Combobox.Empty>No items found</Combobox.Empty>
                {collection.items.map((item) => (
                  <Combobox.Item item={item} key={item.value}>
                    {item.label}
                    <Combobox.ItemIndicator />
                  </Combobox.Item>
                ))}
              </Combobox.Content>
            </Combobox.Positioner>
          </Portal>
        </Combobox.Root>
      ))}
    </Stack>
  )
}

const frameworks = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
  { label: 'Angular', value: 'angular' },
  { label: 'Svelte', value: 'svelte' },
  { label: 'Preact', value: 'preact' },
  { label: 'Qwik', value: 'qwik' },
  { label: 'Lit', value: 'lit' },
  { label: 'Alpine.js', value: 'alpinejs' },
  { label: 'Ember', value: 'ember' },
  { label: 'Next.js', value: 'nextjs' },
]

```

### Variants

Use the `variant` prop to adjust the visual style of the combobox.

```tsx
'use client'
import { useListCollection } from '@ark-ui/react/collection'
import { useFilter } from '@ark-ui/react/locale'
import { Portal } from '@ark-ui/react/portal'
import { Stack } from 'styled-system/jsx'
import { Combobox } from '@/components/ui'

export const App = () => {
  const { contains } = useFilter({ sensitivity: 'base' })

  const { collection, filter } = useListCollection({
    initialItems: frameworks,
    filter: contains,
  })

  const variants = ['outline', 'subtle', 'surface'] as const

  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Combobox.Root
          key={variant}
          variant={variant}
          collection={collection}
          onInputValueChange={(e) => filter(e.inputValue)}
        >
          <Combobox.Label>Framework</Combobox.Label>
          <Combobox.Control>
            <Combobox.Input placeholder="Type to search" />
            <Combobox.IndicatorGroup>
              <Combobox.ClearTrigger />
              <Combobox.Trigger />
            </Combobox.IndicatorGroup>
          </Combobox.Control>
          <Portal>
            <Combobox.Positioner>
              <Combobox.Content>
                <Combobox.Empty>No items found</Combobox.Empty>
                {collection.items.map((item) => (
                  <Combobox.Item item={item} key={item.value}>
                    {item.label}
                    <Combobox.ItemIndicator />
                  </Combobox.Item>
                ))}
              </Combobox.Content>
            </Combobox.Positioner>
          </Portal>
        </Combobox.Root>
      ))}
    </Stack>
  )
}

const frameworks = [
  { label: 'React', value: 'react' },
  { label: 'Solid', value: 'solid' },
  { label: 'Vue', value: 'vue' },
  { label: 'Angular', value: 'angular' },
  { label: 'Svelte', value: 'svelte' },
  { label: 'Preact', value: 'preact' },
  { label: 'Qwik', value: 'qwik' },
  { label: 'Lit', value: 'lit' },
  { label: 'Alpine.js', value: 'alpinejs' },
  { label: 'Ember', value: 'ember' },
  { label: 'Next.js', value: 'nextjs' },
]

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `collection`* | - | `ListCollection<T>`<br/>The collection of items |
| `variant` | 'outline' | `'outline' | 'surface' | 'subtle'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |
| `alwaysSubmitOnEnter` | false | `boolean`<br/>Whether to always submit on Enter key press, even if popup is open.
Useful for single-field autocomplete forms where Enter should submit the form. |
| `composite` | true | `boolean`<br/>Whether the combobox is a composed with other composite widgets like tabs |
| `defaultInputValue` | \\ | `string`<br/>The initial value of the combobox's input when rendered.
Use when you don't need to control the value of the combobox's input. |
| `defaultValue` | [] | `string[]`<br/>The initial value of the combobox's selected items when rendered.
Use when you don't need to control the value of the combobox's selected items. |
| `inputBehavior` | \none\ | `'none' | 'autohighlight' | 'autocomplete'`<br/>Defines the auto-completion behavior of the combobox.

- `autohighlight`: The first focused item is highlighted as the user types
- `autocomplete`: Navigating the listbox with the arrow keys selects the item and the input is updated |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `loopFocus` | true | `boolean`<br/>Whether to loop the keyboard navigation through the items |
| `openOnChange` | true | `boolean | ((details: InputValueChangeDetails) => boolean)`<br/>Whether to show the combobox when the input value changes |
| `openOnClick` | false | `boolean`<br/>Whether to open the combobox popup on initial click on the input |
| `openOnKeyPress` | true | `boolean`<br/>Whether to open the combobox on arrow key press |
| `positioning` | { placement: \bottom-start\ } | `PositioningOptions`<br/>The positioning options to dynamically position the menu |
| `selectionBehavior` | \replace\ | `'clear' | 'replace' | 'preserve'`<br/>The behavior of the combobox input when an item is selected

- `replace`: The selected item string is set as the input value
- `clear`: The input value is cleared
- `preserve`: The input value is preserved |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `allowCustomValue` | - | `boolean`<br/>Whether to allow typing custom values in the input |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `autoFocus` | - | `boolean`<br/>Whether to autofocus the input on mount |
| `closeOnSelect` | - | `boolean`<br/>Whether to close the combobox when an item is selected. |
| `defaultHighlightedValue` | - | `string`<br/>The initial highlighted value of the combobox when rendered.
Use when you don't need to control the highlighted value of the combobox. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the combobox when rendered.
Use when you don't need to control the open state of the combobox. |
| `disabled` | - | `boolean`<br/>Whether the combobox is disabled |
| `disableLayer` | - | `boolean`<br/>Whether to disable registering this a dismissable layer |
| `form` | - | `string`<br/>The associate form of the combobox. |
| `highlightedValue` | - | `string`<br/>The controlled highlighted value of the combobox |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  label: string
  control: string
  input: string
  content: string
  trigger: string
  clearTrigger: string
  item: (id: string, index?: number | undefined) => string
  positioner: string
  itemGroup: (id: string | number) => string
  itemGroupLabel: (id: string | number) => string
}>`<br/>The ids of the elements in the combobox. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `inputValue` | - | `string`<br/>The controlled value of the combobox's input |
| `invalid` | - | `boolean`<br/>Whether the combobox is invalid |
| `multiple` | - | `boolean`<br/>Whether to allow multiple selection.

**Good to know:** When `multiple` is `true`, the `selectionBehavior` is automatically set to `clear`.
It is recommended to render the selected items in a separate container. |
| `name` | - | `string`<br/>The `name` attribute of the combobox's input. Useful for form submission |
| `navigate` | - | `(details: NavigateDetails) => void`<br/>Function to navigate to the selected item |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onHighlightChange` | - | `(details: HighlightChangeDetails<T>) => void`<br/>Function called when an item is highlighted using the pointer
or keyboard navigation. |
| `onInputValueChange` | - | `(details: InputValueChangeDetails) => void`<br/>Function called when the input's value changes |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Function called when the popup is opened |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onSelect` | - | `(details: SelectionDetails) => void`<br/>Function called when an item is selected |
| `onValueChange` | - | `(details: ValueChangeDetails<T>) => void`<br/>Function called when a new item is selected |
| `open` | - | `boolean`<br/>The controlled open state of the combobox |
| `placeholder` | - | `string`<br/>The placeholder text of the combobox's input |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |
| `readOnly` | - | `boolean`<br/>Whether the combobox is readonly. This puts the combobox in a "non-editable" mode
but the user can still interact with it |
| `required` | - | `boolean`<br/>Whether the combobox is required |
| `scrollToIndexFn` | - | `(details: ScrollToIndexDetails) => void`<br/>Function to scroll to a specific index |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `value` | - | `string[]`<br/>The controlled value of the combobox's selected items |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `item` | - | `any`<br/>The item to render |
| `persistFocus` | - | `boolean`<br/>Whether hovering outside should clear the highlighted state |

### Trigger

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `focusable` | - | `boolean`<br/>Whether the trigger is focusable |