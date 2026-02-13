# Popover

A floating overlay component for displaying contextual information.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root>
      <Popover.Trigger asChild>
        <Button>Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Popover component to your project:

```bash
npx @park-ui/cli add popover
```

## Usage

```tsx
import { Popover } from '@/components/ui'
```

```tsx
<Popover.Root>
  <Popover.Trigger />
  <Popover.Positioner>
    <Popover.Content>
      <Popover.CloseTrigger />
      <Popover.Arrow>
        <Popover.ArrowTip />
      </Popover.Arrow>
      <Popover.Body>
        <Popover.Title />
      </Popover.Body>
    </Popover.Content>
  </Popover.Positioner>
</Popover.Root>
```

## Shortcuts

The `Popover` provides a shortcuts for common use cases.

### Arrow

The `Popover.Arrow` renders the `Popover.ArrowTip` component within in by
default.

This works:

```tsx
<Popover.Arrow>
  <Popover.ArrowTip />
</Popover.Arrow>
```

This might be more concise, if you don't need to customize the arrow tip.

```tsx
<Popover.Arrow />
```

## Examples

### Controlled

Use the `open` and `onOpenChange` to control the visibility of the popover.

```tsx
'use client'
import { Portal } from '@ark-ui/react/portal'
import { useState } from 'react'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  const [open, setOpen] = useState(false)
  return (
    <Popover.Root open={open} onOpenChange={(e) => setOpen(e.open)}>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Lazy Mount

Use the `lazyMounted` and/or `unmountOnExit` prop to defer the mounting of the popover content until it's opened.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root lazyMount unmountOnExit>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Placement

Use the `positioning.placement` prop to change the position of the popover.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root positioning={{ placement: 'right' }}>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Offset

Use the `positioning.offset` prop to adjust the position of the popover content.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root positioning={{ offset: { crossAxis: 0, mainAxis: 0 } }}>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Same Width

Use the `positioning.sameWidth` prop to make the popover content the same width
as the trigger.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root positioning={{ sameWidth: true }}>
      <Popover.Trigger asChild>
        <Button variant="outline" minW="50%">
          Open Popover
        </Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content width="auto">
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Nested

To use the `Popover` within a `Popover`, you need to avoid portalling the nested `Popover.Positioner` to the document's body.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.Footer>
              <Popover.Root>
                <Popover.Trigger asChild>
                  <Button variant="outline" size="sm">
                    Open Nested Popover
                  </Button>
                </Popover.Trigger>
                <Popover.Positioner>
                  <Popover.Content>
                    <Popover.Arrow />
                    <Popover.Body>
                      <Popover.Title>Title</Popover.Title>
                      <Popover.Description>Description</Popover.Description>
                    </Popover.Body>
                  </Popover.Content>
                </Popover.Positioner>
              </Popover.Root>
            </Popover.Footer>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Form

Here's an example of a popover with a form inside.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Field, Input, Popover, Textarea } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Header>
              <Popover.Title>Report an issue</Popover.Title>
              <Popover.Description>Please fill out the form below.</Popover.Description>
            </Popover.Header>
            <Popover.Body gap="4">
              <Field.Root>
                <Field.Label>Title</Field.Label>
                <Input placeholder="A descriptive title " />
              </Field.Root>
              <Field.Root>
                <Field.Label>Description</Field.Label>
                <Textarea autoresize placeholder="Describe the issue" />
              </Field.Root>
            </Popover.Body>
            <Popover.Footer>
              <Button width="full">Save</Button>
            </Popover.Footer>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Initial Focus

Use the `initialFocusEl` prop to set the initial focus of the popover content.

```tsx
'use client'
import { Portal } from '@ark-ui/react/portal'
import { useRef } from 'react'
import { Button, CloseButton, Field, Input, Popover, Textarea } from '@/components/ui'

export const App = () => {
  const ref = useRef<HTMLTextAreaElement>(null)

  return (
    <Popover.Root initialFocusEl={() => ref.current}>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content>
            <Popover.Arrow />
            <Popover.Header>
              <Popover.Title>Report an issue</Popover.Title>
              <Popover.Description>Please fill out the form below.</Popover.Description>
            </Popover.Header>
            <Popover.Body gap="4">
              <Field.Root>
                <Field.Label>Title</Field.Label>
                <Input placeholder="A descriptive title " />
              </Field.Root>
              <Field.Root>
                <Field.Label>Description</Field.Label>
                <Textarea ref={ref} autoresize placeholder="Describe the issue" />
              </Field.Root>
            </Popover.Body>
            <Popover.Footer>
              <Button width="full">Save</Button>
            </Popover.Footer>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Custom Background

Use the `--popover-bg` CSS variable to change the background color of the
popover content and its arrow.

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Popover.Root lazyMount unmountOnExit>
      <Popover.Trigger asChild>
        <Button variant="outline">Open Popover</Button>
      </Popover.Trigger>
      <Portal>
        <Popover.Positioner>
          <Popover.Content css={{ '--popover-bg': 'lightblue' }}>
            <Popover.Arrow />
            <Popover.Body>
              <Popover.Title>Title</Popover.Title>
              <Popover.Description>Description</Popover.Description>
            </Popover.Body>
            <Popover.CloseTrigger asChild>
              <CloseButton />
            </Popover.CloseTrigger>
          </Popover.Content>
        </Popover.Positioner>
      </Portal>
    </Popover.Root>
  )
}

```

### Within Dialog

To use the `Popover` within a `Dialog`, you need to avoid portalling the `Popover.Positioner` to the document's body. 

If you have set `scrollBehavior="inside"` on the `Dialog`, you need to:
- Set the popover positioning to `fixed` to avoid the popover from being clipped
  by the dialog.
- Set `hideWhenDetached` to `true` to hide the popover when the trigger is
  scrolled out of view.

```tsx
<Popover.Root positioning={{ strategy: "fixed", hideWhenDetached: true }}>
  {/* ... */}
</Popover.Root>
```

```tsx
import { Portal } from '@ark-ui/react/portal'
import { Button, CloseButton, Dialog, Popover } from '@/components/ui'

export const App = () => {
  return (
    <Dialog.Root>
      <Dialog.Trigger asChild>
        <Button variant="outline">Open Dialog</Button>
      </Dialog.Trigger>
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content>
            <Dialog.CloseTrigger asChild>
              <CloseButton />
            </Dialog.CloseTrigger>
            <Dialog.Header>
              <Dialog.Title>Popover in Dialog</Dialog.Title>
            </Dialog.Header>
            <Dialog.Body>
              This popover is inside a dialog. Click the button below to open the
            </Dialog.Body>
            <Dialog.Footer>
              <Dialog.ActionTrigger asChild>
                <Button variant="outline">Close</Button>
              </Dialog.ActionTrigger>
              <Popover.Root>
                <Popover.Trigger asChild>
                  <Button>Open Popover</Button>
                </Popover.Trigger>
                <Popover.Positioner>
                  <Popover.Content>
                    <Popover.Arrow />
                    <Popover.Body>
                      <Popover.Title>Title</Popover.Title>
                      <Popover.Description>Description</Popover.Description>
                    </Popover.Body>
                    <Popover.CloseTrigger asChild>
                      <CloseButton />
                    </Popover.CloseTrigger>
                  </Popover.Content>
                </Popover.Positioner>
              </Popover.Root>
            </Dialog.Footer>
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `autoFocus` | true | `boolean`<br/>Whether to automatically set focus on the first focusable
content within the popover when opened. |
| `closeOnEscape` | true | `boolean`<br/>Whether to close the popover when the escape key is pressed. |
| `closeOnInteractOutside` | true | `boolean`<br/>Whether to close the popover when the user clicks outside of the popover. |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `modal` | false | `boolean`<br/>Whether the popover should be modal. When set to `true`:
- interaction with outside elements will be disabled
- only popover content will be visible to screen readers
- scrolling is blocked
- focus is trapped within the popover |
| `portalled` | true | `boolean`<br/>Whether the popover is portalled. This will proxy the tabbing behavior regardless of the DOM position
of the popover content. |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the popover when rendered.
Use when you don't need to control the open state of the popover. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  anchor: string
  trigger: string
  content: string
  title: string
  description: string
  closeTrigger: string
  positioner: string
  arrow: string
}>`<br/>The ids of the elements in the popover. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `initialFocusEl` | - | `() => HTMLElement | null`<br/>The element to focus on when the popover is opened. |
| `onEscapeKeyDown` | - | `(event: KeyboardEvent) => void`<br/>Function called when the escape key is pressed |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Function invoked when the popover opens or closes |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onRequestDismiss` | - | `(event: LayerDismissEvent) => void`<br/>Function called when this layer is closed due to a parent layer being closed |
| `open` | - | `boolean`<br/>The controlled open state of the popover |
| `persistentElements` | - | `(() => Element | null)[]`<br/>Returns the persistent elements that:
- should not have pointer-events disabled
- should not trigger the dismiss event |
| `positioning` | - | `PositioningOptions`<br/>The user provided options used to position the popover content |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |