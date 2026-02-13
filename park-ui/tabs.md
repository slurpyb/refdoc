# Tabs

A component for organizing content into switchable panels.

```tsx
import { Tabs } from '@/components/ui'

export const App = () => {
  return (
    <Tabs.Root defaultValue="react">
      <Tabs.List>
        <Tabs.Trigger value="react">React</Tabs.Trigger>
        <Tabs.Trigger value="solid">Solid</Tabs.Trigger>
        <Tabs.Trigger value="svelte">Svelte</Tabs.Trigger>
        <Tabs.Trigger value="vue">Vue</Tabs.Trigger>
        <Tabs.Indicator />
      </Tabs.List>
      <Tabs.Content value="react">Know React? Check out Solid!</Tabs.Content>
      <Tabs.Content value="solid">Know Solid? Check out Svelte!</Tabs.Content>
      <Tabs.Content value="svelte">Know Solid? Check out Vue!</Tabs.Content>
      <Tabs.Content value="vue">Know Vue? Check out React!</Tabs.Content>
    </Tabs.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Tabs component to your project:

```bash
npx @park-ui/cli add tabs
```

## Usage

```tsx
import { Tabs } from '@/components/ui'
```

```tsx
<Tabs.Root>
  <Tabs.List>
    <Tabs.Trigger />
    <Tabs.Indicator />
  </Tabs.List>
  <Tabs.Content />
</Tabs.Root>
```

## Examples

Use the `size` prop to change the size of the tabs.

```tsx
import { Stack } from 'styled-system/jsx'
import { Tabs } from '@/components/ui'

export const App = () => {
  const sizes = ['sm', 'md', 'lg'] as const

  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Tabs.Root defaultValue="react" size={size} key={size}>
          <Tabs.List>
            <Tabs.Trigger value="react">React</Tabs.Trigger>
            <Tabs.Trigger value="solid">Solid</Tabs.Trigger>
            <Tabs.Trigger value="svelte">Svelte</Tabs.Trigger>
            <Tabs.Trigger value="vue">Vue</Tabs.Trigger>
            <Tabs.Indicator />
          </Tabs.List>
          <Tabs.Content value="react" />
          <Tabs.Content value="solid" />
          <Tabs.Content value="svelte" />
          <Tabs.Content value="vue" />
        </Tabs.Root>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the appearance of the tabs.

```tsx
import { Stack } from 'styled-system/jsx'
import { Tabs } from '@/components/ui'

export const App = () => {
  const variants = ['line', 'subtle', 'enclosed'] as const

  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Tabs.Root defaultValue="react" variant={variant} key={variant}>
          <Tabs.List>
            <Tabs.Trigger value="react">React</Tabs.Trigger>
            <Tabs.Trigger value="solid">Solid</Tabs.Trigger>
            <Tabs.Trigger value="svelte">Svelte</Tabs.Trigger>
            <Tabs.Trigger value="vue">Vue</Tabs.Trigger>
            <Tabs.Indicator />
          </Tabs.List>
          <Tabs.Content value="react" />
          <Tabs.Content value="solid" />
          <Tabs.Content value="svelte" />
          <Tabs.Content value="vue" />
        </Tabs.Root>
      ))}
    </Stack>
  )
}

```

### Orientation

Use the `orientation` prop to change the orientation of the tabs.

```tsx
import { Tabs } from '@/components/ui'

export const App = () => {
  return (
    <Tabs.Root defaultValue="react" orientation="vertical" variant="line">
      <Tabs.List>
        <Tabs.Trigger value="react">React</Tabs.Trigger>
        <Tabs.Trigger value="solid">Solid</Tabs.Trigger>
        <Tabs.Trigger value="svelte">Svelte</Tabs.Trigger>
        <Tabs.Trigger value="vue">Vue</Tabs.Trigger>
        <Tabs.Indicator />
      </Tabs.List>
      <Tabs.Content value="react" />
      <Tabs.Content value="solid" />
      <Tabs.Content value="svelte" />
      <Tabs.Content value="vue" />
    </Tabs.Root>
  )
}

```

### Lazy Loading

Optimize performance by using the `lazyMount` and `unmountOnExit` props to conditionally render tab content. 

```tsx
'use client'
import { useEffect, useState } from 'react'
import { Tabs } from '@/components/ui'

export const App = () => {
  return (
    <Tabs.Root lazyMount unmountOnExit defaultValue="tab-1">
      <Tabs.List>
        <Tabs.Trigger value="tab-1">Tab 1</Tabs.Trigger>
        <Tabs.Trigger value="tab-2">Tab 2</Tabs.Trigger>
        <Tabs.Trigger value="tab-3">Tab 3</Tabs.Trigger>
        <Tabs.Indicator />
      </Tabs.List>
      <Tabs.Content value="tab-1">
        Tab 1: Content <TickValue />
      </Tabs.Content>
      <Tabs.Content value="tab-2">
        Tab 2: Content <TickValue />
      </Tabs.Content>
      <Tabs.Content value="tab-3">
        Tab 3: Content <TickValue />
      </Tabs.Content>
    </Tabs.Root>
  )
}

const TickValue = () => {
  const [value, setValue] = useState(0)

  useEffect(() => {
    const intervalId = window.setInterval(() => {
      setValue((v) => v + 1)
    }, 1000)
    return () => {
      window.clearInterval(intervalId)
    }
  }, [])

  return <span style={{ fontWeight: 'bold', color: 'tomato', padding: 4 }}>{value}</span>
}

```

### Fitted

Use the `fitted` prop to make the tabs fit the width of the container.

```tsx
import { Stack } from 'styled-system/jsx'
import { Tabs } from '@/components/ui'

export const App = () => {
  const variants = ['line', 'subtle', 'enclosed'] as const

  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Tabs.Root defaultValue="react" variant={variant} key={variant} fitted>
          <Tabs.List>
            <Tabs.Trigger value="react">React</Tabs.Trigger>
            <Tabs.Trigger value="solid">Solid</Tabs.Trigger>
            <Tabs.Trigger value="svelte">Svelte</Tabs.Trigger>
            <Tabs.Trigger value="vue">Vue</Tabs.Trigger>
            <Tabs.Indicator />
          </Tabs.List>
          <Tabs.Content value="react" />
          <Tabs.Content value="solid" />
          <Tabs.Content value="svelte" />
          <Tabs.Content value="vue" />
        </Tabs.Root>
      ))}
    </Stack>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg'` |
| `variant` | 'line' | `'line' | 'subtle' | 'enclosed'` |
| `activationMode` | \automatic\ | `'manual' | 'automatic'`<br/>The activation mode of the tabs. Can be `manual` or `automatic`
- `manual`: Tabs are activated when clicked or press `enter` key.
- `automatic`: Tabs are activated when receiving focus |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `loopFocus` | true | `boolean`<br/>Whether the keyboard navigation will loop from last tab to first, and vice versa. |
| `orientation` | \horizontal\ | `'horizontal' | 'vertical'`<br/>The orientation of the tabs. Can be `horizontal` or `vertical`
- `horizontal`: only left and right arrow key navigation will work.
- `vertical`: only up and down arrow key navigation will work. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `fitted` | - | `boolean` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `composite` | - | `boolean`<br/>Whether the tab is composite |
| `defaultValue` | - | `string`<br/>The initial selected tab value when rendered.
Use when you don't need to control the selected tab value. |
| `deselectable` | - | `boolean`<br/>Whether the active tab can be deselected when clicking on it. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  trigger: (value: string) => string
  list: string
  content: (value: string) => string
  indicator: string
}>`<br/>The ids of the elements in the tabs. Useful for composition. |
| `navigate` | - | `(details: NavigateDetails) => void`<br/>Function to navigate to the selected tab when clicking on it.
Useful if tab triggers are anchor elements. |
| `onFocusChange` | - | `(details: FocusChangeDetails) => void`<br/>Callback to be called when the focused tab changes |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Callback to be called when the selected/active tab changes |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `value` | - | `string`<br/>The controlled selected tab value |

### TabContent

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string`<br/>The value of the tab |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### TabTrigger

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string`<br/>The value of the tab |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean`<br/>Whether the tab is disabled |