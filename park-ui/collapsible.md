# Collapsible

A component for showing and hiding content with smooth transitions.

```tsx
import { Box } from 'styled-system/jsx'
import { Button, Collapsible } from '@/components/ui'

export const App = () => {
  return (
    <Collapsible.Root>
      <Collapsible.Trigger asChild>
        <Button variant="outline">Toggle</Button>
      </Collapsible.Trigger>
      <Collapsible.Content>
        <Box p="4" mt="3" borderWidth="1px">
          Park UI beautifully-designed, accessible components system and code distribution platform.
          Built with Panda CSS and supporting a wide range of JS frameworks
        </Box>
      </Collapsible.Content>
    </Collapsible.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Collapsible component to your project:

```bash
npx @park-ui/cli add collapsible
```

## Usage

```tsx
import { Collapsible } from '@/components/ui'
```

```tsx
<Collapsible.Root>
  <Collapsible.Trigger>Toggle</Collapsible.Trigger>
  <Collapsible.Content>Content to show/hide</Collapsible.Content>
</Collapsible.Root>
```

## Examples

### Lazy Mount

Use the `lazyMount` prop to mount the content only when the collapsible is open.

```tsx
import { Box } from 'styled-system/jsx'
import { Button, Collapsible } from '@/components/ui'

export const App = () => {
  return (
    <Collapsible.Root lazyMount>
      <Collapsible.Trigger asChild>
        <Button variant="outline">Toggle</Button>
      </Collapsible.Trigger>
      <Collapsible.Content>
        <Box p="4" mt="3" borderWidth="1px">
          If you inspect the DOM, you'll notice that the content is unmounted when collapsed. This
          is useful for performance reasons when you have a lot of collapsible content.
        </Box>
      </Collapsible.Content>
    </Collapsible.Root>
  )
}

```

### Unmount on Exit

Use the `unmountOnExit` prop to unmount the content when the collapsible is closed.

```tsx
import { Box } from 'styled-system/jsx'
import { Button, Collapsible } from '@/components/ui'

export const App = () => {
  return (
    <Collapsible.Root unmountOnExit>
      <Collapsible.Trigger asChild>
        <Button variant="outline">Toggle</Button>
      </Collapsible.Trigger>
      <Collapsible.Content>
        <Box p="4" mt="3" borderWidth="1px">
          If you inspect the DOM, you'll notice that the content will be initially mounted and
          unmounted when collapsed. This is useful for improving performance and preventing
          background processes (like timers or API calls) from running when the content is hidden.
        </Box>
      </Collapsible.Content>
    </Collapsible.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `collapsedHeight` | - | `string | number`<br/>The height of the content when collapsed. |
| `collapsedWidth` | - | `string | number`<br/>The width of the content when collapsed. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the collapsible when rendered.
Use when you don't need to control the open state of the collapsible. |
| `disabled` | - | `boolean`<br/>Whether the collapsible is disabled. |
| `ids` | - | `Partial<{ root: string; content: string; trigger: string }>`<br/>The ids of the elements in the collapsible. Useful for composition. |
| `onExitComplete` | - | `VoidFunction`<br/>The callback invoked when the exit animation completes. |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>The callback invoked when the open state changes. |
| `open` | - | `boolean`<br/>The controlled open state of the collapsible. |