# Tooltip

A component for displaying contextual information on hover or focus.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip content="This is the tooltip content">
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

## Installation

Use the Park UI CLI to add the Tooltip component to your project:

```bash
npx @park-ui/cli add tooltip
```

## Usage

```tsx
import { Tooltip } from '@/components/ui'
```

```tsx
<Tooltip content="This is the tooltip content">
  <button>Hover me</button>
</Tooltip>
```

## Examples

### Arrow

Use the `showArrow` prop to show an arrow on the tooltip.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip showArrow content="This is the tooltip content">
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

### Placement

Use the `positioning.placement` prop to change the position of the tooltip.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip content="This is the tooltip content" positioning={{ placement: 'right-end' }}>
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

### Offset

Use the `positioning.offset` prop to change the offset of the tooltip.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip
      content="This is the tooltip content"
      positioning={{ offset: { mainAxis: 24, crossAxis: 24 } }}
    >
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

### Delay

Use the `openDelay` and `closeDelay` prop to change the delay of the tooltip.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip content="This is the tooltip content" closeDelay={0} openDelay={0}>
      <Button variant="outline" size="sm">
        Delay (open: 0ms, close: 0ms)
      </Button>
    </Tooltip>
  )
}

```

### Custom Background

Use the `--tooltip-bg` CSS variable to change the background color of the tooltip.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip
      showArrow
      content="This is the tooltip content"
      contentProps={{
        style: {
          ['--tooltip-bg' as string]: 'tomato',
        },
      }}
    >
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

### Controlled

Use the `open` and `onOpenChange` prop to control the visibility of the tooltip.

```tsx
'use client'
import { useState } from 'react'
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  const [open, setOpen] = useState(false)
  return (
    <Tooltip
      content="This is the tooltip content"
      open={open}
      onOpenChange={(e) => setOpen(e.open)}
    >
      <Button variant="outline" size="sm">
        {open ? 'Hide' : 'Show'} Tooltip
      </Button>
    </Tooltip>
  )
}

```

### Interactive

Use the `interactive` prop to keep the tooltip open when interacting with its content.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip content="This is the tooltip content" interactive>
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

### Disabled

Use the `disabled` prop to disable the tooltip. When disabled, the tooltip will not be shown.

```tsx
import { Button, Tooltip } from '@/components/ui'

export const App = () => {
  return (
    <Tooltip content="This is the tooltip content" disabled>
      <Button variant="outline" size="sm">
        Hover me
      </Button>
    </Tooltip>
  )
}

```

### With Avatar

Here's an example of how to use the `Tooltip` component with an `Avatar` component.

```tsx
import { useId } from 'react'
import { Avatar, Tooltip } from '@/components/ui'

export const App = () => {
  const id = useId()

  return (
    <Tooltip ids={{ trigger: id }} content="Christian Busch is online">
      <Avatar.Root ids={{ root: id }} size="lg">
        <Avatar.Image src="https://shorturl.at/gaV8r" />
        <Avatar.Fallback name="Christian Busch" />
      </Avatar.Root>
    </Tooltip>
  )
}

```

### With Switch

Here's an example of how to wrap `Tooltip` around a `Switch` component.

```tsx
import { useId } from 'react'
import { Switch, Tooltip } from '@/components/ui'

export const App = () => {
  const id = useId()
  return (
    <Tooltip ids={{ trigger: id }} content="This is a tooltip">
      <Switch.Root ids={{ root: id }}>
        <Switch.HiddenInput />
        <Switch.Control />
        <Switch.Label>Switch with tooltip</Switch.Label>
      </Switch.Root>
    </Tooltip>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `closeDelay` | 150 | `number`<br/>The close delay of the tooltip. |
| `closeOnClick` | true | `boolean`<br/>Whether the tooltip should close on click |
| `closeOnEscape` | true | `boolean`<br/>Whether to close the tooltip when the Escape key is pressed. |
| `closeOnPointerDown` | true | `boolean`<br/>Whether to close the tooltip on pointerdown. |
| `closeOnScroll` | true | `boolean`<br/>Whether the tooltip should close on scroll |
| `interactive` | false | `boolean`<br/>Whether the tooltip's content is interactive.
In this mode, the tooltip will remain open when user hovers over the content. |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `openDelay` | 400 | `number`<br/>The open delay of the tooltip. |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `aria-label` | - | `string`<br/>Custom label for the tooltip. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the tooltip when rendered.
Use when you don't need to control the open state of the tooltip. |
| `disabled` | - | `boolean`<br/>Whether the tooltip is disabled |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{ trigger: string; content: string; arrow: string; positioner: string }>`<br/>The ids of the elements in the tooltip. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Function called when the tooltip is opened. |
| `open` | - | `boolean`<br/>The controlled open state of the tooltip |
| `positioning` | - | `PositioningOptions`<br/>The user provided options used to position the popover content |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |