# Menu

A dropdown component for displaying a list of actions or options.

```tsx
import { Button, Menu } from '@/components/ui'

export const App = () => {
  return (
    <Menu.Root>
      <Menu.Trigger asChild>
        <Button variant="outline">
          File
          <Menu.Indicator />
        </Button>
      </Menu.Trigger>
      <Menu.Positioner>
        <Menu.Content>
          <Menu.Item value="new-file">New File</Menu.Item>
          <Menu.Item value="new-folder">New Folder</Menu.Item>
          <Menu.Item value="open">Open</Menu.Item>
          <Menu.Item value="save">Save</Menu.Item>
        </Menu.Content>
      </Menu.Positioner>
    </Menu.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Menu component to your project:

```bash
npx @park-ui/cli add menu
```

## Usage

```tsx
import { Menu } from '@/components/ui'
```

```tsx
<Menu.Root>
  <Menu.Trigger />
  <Menu.Positioner>
    <Menu.Content>
      <Menu.Arrow />
      <Menu.Item />
      <Menu.ItemGroup>
        <Menu.Item />
      </Menu.ItemGroup>
      <Menu.Separator />
      <Menu.CheckboxItem>
        <Menu.ItemIndicator />
      </Menu.CheckboxItem>
      <Menu.RadioItemGroup>
        <Menu.RadioItem>
          <Menu.ItemIndicator />
        </Menu.RadioItem>
      </Menu.RadioItemGroup>
    </Menu.Content>
  </Menu.Positioner>
</Menu.Root>
```


## Examples

### Sizes

Use the `size` prop to adjust the size of the menu items.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Button, Menu } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg'] as const

  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <Menu.Root key={size} size={size}>
          <Menu.Trigger asChild>
            <Button variant="outline" size={size}>
              File
              <Menu.Indicator />
            </Button>
          </Menu.Trigger>
          <Menu.Positioner>
            <Menu.Content>
              <Menu.Item value="new-file">New File</Menu.Item>
              <Menu.Item value="open-file">Open File</Menu.Item>
              <Menu.Separator />
              <Menu.Item value="save">Save</Menu.Item>
              <Menu.Item value="save-as">Save As</Menu.Item>
              <Menu.Item value="recent-files">Recent Files</Menu.Item>
            </Menu.Content>
          </Menu.Positioner>
        </Menu.Root>
      ))}
    </Wrap>
  )
}

```

### Context Menu

Use the `Menu.ContextTrigger` component to create a context menu.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Center } from 'styled-system/jsx'
import { Menu } from '@/components/ui'

export const App = () => {
  return (
    <Menu.Root>
      <Menu.ContextTrigger width="full">
        <Center
          height="40"
          userSelect="none"
          borderWidth="2px"
          borderStyle="dashed"
          rounded="lg"
          padding="4"
        >
          Right click in explorer
        </Center>
      </Menu.ContextTrigger>
      <Portal>
        <Menu.Positioner>
          <Menu.Content>
            <Menu.Item value="new-file">New File</Menu.Item>
            <Menu.Item value="new-folder">New Folder</Menu.Item>
            <Menu.Item value="copy-path">Copy Path</Menu.Item>
            <Menu.Item value="reveal-explorer">Reveal in File Explorer</Menu.Item>
            <Menu.Item value="properties">Properties</Menu.Item>
          </Menu.Content>
        </Menu.Positioner>
      </Portal>
    </Menu.Root>
  )
}

```

### Group

Use the `Menu.ItemGroup` component to group related menu items.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, Menu } from '@/components/ui'

export const App = () => {
  return (
    <Menu.Root>
      <Menu.Trigger asChild>
        <Button variant="outline">View</Button>
      </Menu.Trigger>
      <Portal>
        <Menu.Positioner>
          <Menu.Content>
            <Menu.ItemGroup>
              <Menu.ItemGroupLabel>Sort by</Menu.ItemGroupLabel>
              <Menu.Item value="name">Name</Menu.Item>
              <Menu.Item value="date-modified">Date Modified</Menu.Item>
              <Menu.Item value="size">Size</Menu.Item>
              <Menu.Item value="type">Type</Menu.Item>
            </Menu.ItemGroup>
            <Menu.ItemGroup>
              <Menu.ItemGroupLabel>View Options</Menu.ItemGroupLabel>
              <Menu.Item value="details">Details</Menu.Item>
              <Menu.Item value="icons">Large Icons</Menu.Item>
              <Menu.Item value="list">List</Menu.Item>
            </Menu.ItemGroup>
          </Menu.Content>
        </Menu.Positioner>
      </Portal>
    </Menu.Root>
  )
}

```

### Submenu

Here's an example of how to create a submenu.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { ChevronRightIcon } from 'lucide-react'
import { Button, Menu } from '@/components/ui'

export const App = () => {
  return (
    <Menu.Root>
      <Menu.Trigger asChild>
        <Button variant="outline" colorPalette="gray">
          Tools
          <Menu.Indicator />
        </Button>
      </Menu.Trigger>
      <Portal>
        <Menu.Positioner>
          <Menu.Content>
            <Menu.Item value="find-files">Find Files</Menu.Item>
            <Menu.Item value="search-replace">Search & Replace</Menu.Item>
            <Menu.Item value="compare-files">Compare Files</Menu.Item>
            <Menu.Root>
              <Menu.TriggerItem justifyContent="space-between">
                Git
                <ChevronRightIcon />
              </Menu.TriggerItem>
              <Portal>
                <Menu.Positioner>
                  <Menu.Content>
                    <Menu.Item value="git-status">Status</Menu.Item>
                    <Menu.Item value="git-commit">Commit Changes</Menu.Item>
                    <Menu.Item value="git-history">View History</Menu.Item>
                  </Menu.Content>
                </Menu.Positioner>
              </Portal>
            </Menu.Root>
            <Menu.Item value="terminal">Open Terminal</Menu.Item>
          </Menu.Content>
        </Menu.Positioner>
      </Portal>
    </Menu.Root>
  )
}

```

### Radio Group

Here's an example of how to create a menu with radio items.

<ComponentExample name="radioGroup" />

### Checkbox Items

Here's an example of how to create a menu with checkbox items.

```tsx
'use client'
import { useCheckboxGroup } from '@ark-ui/react/checkbox'
import { Button, Menu } from '@/components/ui'

export const App = () => {
  const items = [
    { title: 'Enable Notifications', value: 'notifications' },
    { title: 'Dark Mode', value: 'dark-mode' },
    { title: 'Show Tooltips', value: 'tooltips' },
  ]

  const group = useCheckboxGroup({ defaultValue: ['notifications'] })

  return (
    <Menu.Root>
      <Menu.Trigger asChild>
        <Button variant="surface">
          Settings
          <Menu.Indicator />
        </Button>
      </Menu.Trigger>
      <Menu.Positioner>
        <Menu.Content>
          {items.map(({ title, value }) => (
            <Menu.CheckboxItem
              key={value}
              value={value}
              checked={group.isChecked(value)}
              onCheckedChange={() => group.toggleValue(value)}
            >
              {title}
              <Menu.ItemIndicator />
            </Menu.CheckboxItem>
          ))}
        </Menu.Content>
      </Menu.Positioner>
    </Menu.Root>
  )
}

```

### Avatar

Here's an example that composes the `Menu` with the `Avatar` component to display a menu underneath an avatar.

<ComponentExample name="withAvatar" />

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg' | 'xl'` |
| `closeOnSelect` | true | `boolean`<br/>Whether to close the menu when an option is selected |
| `composite` | true | `boolean`<br/>Whether the menu is a composed with other composite widgets like a combobox or tabs |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `loopFocus` | false | `boolean`<br/>Whether to loop the keyboard navigation. |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `typeahead` | true | `boolean`<br/>Whether the pressing printable characters should trigger typeahead navigation |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `anchorPoint` | - | `Point`<br/>The positioning point for the menu. Can be set by the context menu trigger or the button trigger. |
| `aria-label` | - | `string`<br/>The accessibility label for the menu |
| `defaultHighlightedValue` | - | `string`<br/>The initial highlighted value of the menu item when rendered.
Use when you don't need to control the highlighted value of the menu item. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the menu when rendered.
Use when you don't need to control the open state of the menu. |
| `highlightedValue` | - | `string`<br/>The controlled highlighted value of the menu item. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  trigger: string
  contextTrigger: string
  content: string
  groupLabel: (id: string) => string
  group: (id: string) => string
  positioner: string
  arrow: string
}>`<br/>The ids of the elements in the menu. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `navigate` | - | `(details: NavigateDetails) => void`<br/>Function to navigate to the selected item if it's an anchor element |
| `onEscapeKeyDown` | - | `(event: KeyboardEvent) => void`<br/>Function called when the escape key is pressed |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onHighlightChange` | - | `(details: HighlightChangeDetails) => void`<br/>Function called when the highlighted menu item changes. |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Function called when the menu opens or closes |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onRequestDismiss` | - | `(event: LayerDismissEvent) => void`<br/>Function called when this layer is closed due to a parent layer being closed |
| `onSelect` | - | `(details: SelectionDetails) => void`<br/>Function called when a menu item is selected. |
| `open` | - | `boolean`<br/>The controlled open state of the menu |
| `positioning` | - | `PositioningOptions`<br/>The options used to dynamically position the menu |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string`<br/>The unique value of the menu item option. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `closeOnSelect` | - | `boolean`<br/>Whether the menu should be closed when the option is selected. |
| `disabled` | - | `boolean`<br/>Whether the menu item is disabled |
| `onSelect` | - | `VoidFunction`<br/>The function to call when the item is selected |
| `valueText` | - | `string`<br/>The textual value of the option. Used in typeahead navigation of the menu.
If not provided, the text content of the menu item will be used. |

### RadioItemGroup

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `onValueChange` | - | `(e: ValueChangeDetails) => void` |
| `value` | - | `string` |

### RadioItem

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string`<br/>The value of the option |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `closeOnSelect` | - | `boolean`<br/>Whether the menu should be closed when the option is selected. |
| `disabled` | - | `boolean`<br/>Whether the menu item is disabled |
| `valueText` | - | `string`<br/>The textual value of the option. Used in typeahead navigation of the menu.
If not provided, the text content of the menu item will be used. |