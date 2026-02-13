# Splitter

A layout component for creating resizable split panes and panels.

```tsx
import { Splitter } from '@/components/ui'

export const App = () => {
  return (
    <Splitter.Root panels={[{ id: 'a' }, { id: 'b' }]}>
      <Splitter.Panel id="a">A</Splitter.Panel>
      <Splitter.ResizeTrigger id="a:b" aria-label="Resize" />
      <Splitter.Panel id="b">B</Splitter.Panel>
    </Splitter.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Splitter component to your project:

```bash
npx @park-ui/cli add splitter
```

## Usage

```tsx
import { Splitter } from '@/components/ui'
```

```tsx
<Splitter.Root>
  <Splitter.Panel />
  <Splitter.ResizeTrigger />
  <Splitter.Panel />
</Splitter.Root>
```

## Examples

### Collapsible

Set `collapsible` to true on a panel to make it collapsible. Use `collapsedSize` to control its collapsed size. This can be useful for building sidebar layouts.

```tsx
import { Splitter } from '@/components/ui'

export const App = () => {
  return (
    <Splitter.Root
      defaultSize={[15, 20]}
      panels={[
        { id: 'a', collapsible: true, collapsedSize: 5, minSize: 25, maxSize: 25 },
        { id: 'b', minSize: 50 },
      ]}
    >
      <Splitter.Panel id="a">A</Splitter.Panel>
      <Splitter.ResizeTrigger id="a:b" aria-label="Resize" />
      <Splitter.Panel id="b">B</Splitter.Panel>
    </Splitter.Root>
  )
}

```

### Vertical

Use the `orientation` prop to create a vertical splitter.

```tsx
import { Splitter } from '@/components/ui'

export const App = () => {
  return (
    <Splitter.Root panels={[{ id: 'a' }, { id: 'b' }]} orientation="vertical" minH="64">
      <Splitter.Panel id="a">A</Splitter.Panel>
      <Splitter.ResizeTrigger id="a:b" aria-label="Resize" />
      <Splitter.Panel id="b">B</Splitter.Panel>
    </Splitter.Root>
  )
}

```

### Multiple

Here is an example  with multiple panels.

```tsx
import { Splitter } from '@/components/ui'

export const App = () => {
  return (
    <Splitter.Root
      panels={[
        { id: 'a', minSize: 20 },
        { id: 'b', minSize: 40 },
        { id: 'c', minSize: 20 },
      ]}
      defaultSize={[20, 60, 20]}
    >
      <Splitter.Panel id="a">A</Splitter.Panel>
      <Splitter.ResizeTrigger id="a:b" aria-label="Resize A and B" />
      <Splitter.Panel id="b">B</Splitter.Panel>
      <Splitter.ResizeTrigger id="b:c" aria-label="Resize B and C" />
      <Splitter.Panel id="c">C</Splitter.Panel>
    </Splitter.Root>
  )
}

```

### Store

Use the `useSplitter` hook to control the state of the splitter programmatically.

```tsx
'use client'
import { useSplitter } from '@ark-ui/react/splitter'
import { Stack } from 'styled-system/jsx'
import { Button, Splitter } from '@/components/ui'

export const App = () => {
  const splitter = useSplitter({
    defaultSize: [15, 20],
    panels: [
      { id: 'a', collapsible: true, collapsedSize: 5, minSize: 25, maxSize: 25 },
      { id: 'b', minSize: 50 },
    ],
  })

  return (
    <Stack gap="4" alignItems="start">
      <Button
        onClick={() =>
          splitter.isPanelCollapsed('a') ? splitter.expandPanel('a') : splitter.collapsePanel('a')
        }
        size="xs"
        variant="surface"
      >
        {splitter.isPanelCollapsed('a') ? 'Expand' : 'Collapse'} Panel A
      </Button>
      <Splitter.RootProvider value={splitter}>
        <Splitter.Panel id="a">A</Splitter.Panel>
        <Splitter.ResizeTrigger id="a:b" aria-label="Resize" />
        <Splitter.Panel id="b">B</Splitter.Panel>
      </Splitter.RootProvider>
    </Stack>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `panels`* | - | `PanelData[]`<br/>The size constraints of the panels. |
| `orientation` | \horizontal\ | `'horizontal' | 'vertical'`<br/>The orientation of the splitter. Can be `horizontal` or `vertical` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultSize` | - | `number[]`<br/>The initial size of the panels when rendered.
Use when you don't need to control the size of the panels. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  resizeTrigger: (id: string) => string
  label: (id: string) => string
  panel: (id: string | number) => string
}>`<br/>The ids of the elements in the splitter. Useful for composition. |
| `keyboardResizeBy` | - | `number`<br/>The number of pixels to resize the panel by when the keyboard is used. |
| `nonce` | - | `string`<br/>The nonce for the injected splitter cursor stylesheet. |
| `onCollapse` | - | `(details: ExpandCollapseDetails) => void`<br/>Function called when a panel is collapsed. |
| `onExpand` | - | `(details: ExpandCollapseDetails) => void`<br/>Function called when a panel is expanded. |
| `onResize` | - | `(details: ResizeDetails) => void`<br/>Function called when the splitter is resized. |
| `onResizeEnd` | - | `(details: ResizeEndDetails) => void`<br/>Function called when the splitter resize ends. |
| `onResizeStart` | - | `() => void`<br/>Function called when the splitter resize starts. |
| `size` | - | `number[]`<br/>The controlled size data of the panels |

### Panel

| Prop | Default | Type |
| --- | --- | --- |
| `id`* | - | `string` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### ResizeTrigger

| Prop | Default | Type |
| --- | --- | --- |
| `id`* | - | ``${string}:${string}`` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean` |